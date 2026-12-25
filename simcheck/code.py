"""Python source normalisation for code-plagiarism evidence.

Two complementary views:

1. **Token stream** (``tokenize``): comments and standalone strings
   (docstrings) removed, every user identifier mapped to ``ID``, literals
   mapped to ``STR``/``NUM``. Winnowed k-grams over this stream survive
   renaming, comment changes and (because fingerprints are a set) function
   re-ordering.
2. **AST function fingerprints** (``ast``): each function is canonicalised
   (docstring dropped, names replaced by ``v0, v1, ...`` in order of first
   use, string constants blanked) and hashed. The multiset of function hashes
   is order-independent.
"""
from __future__ import annotations

import ast
import builtins
import copy
import io
import keyword
import token as tok
import tokenize
from collections import Counter
from dataclasses import dataclass, field

from .fingerprint import containment, jaccard, shingles, stable_hash, winnow

BUILTIN_NAMES = frozenset(dir(builtins))
KEYWORDS = frozenset(keyword.kwlist) | frozenset(getattr(keyword, "softkwlist", []))


@dataclass(frozen=True)
class CodeToken:
    norm: str
    line: int


def _raw_tokens(src: str):
    try:
        return list(tokenize.generate_tokens(io.StringIO(src).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return None


def normalized_code_tokens(src: str, rename: bool = True) -> list[CodeToken]:
    """Normalised token stream with original line numbers.

    With ``rename=False`` identifiers are kept verbatim (used as a baseline).
    Falls back to whitespace splitting if the file cannot be tokenised.
    """
    toks = _raw_tokens(src)
    if toks is None:
        return [CodeToken(w, i + 1) for i, line in enumerate(src.splitlines()) for w in line.split()]
    out: list[CodeToken] = []
    prev_sig = None  # previous significant token type
    skip_nl = False
    sig = [t for t in toks if t.type not in (tokenize.COMMENT, tokenize.NL, tokenize.ENCODING)]
    for idx, t in enumerate(sig):
        ttype = t.type
        if ttype == tokenize.ENDMARKER:
            break
        if ttype == tokenize.STRING:
            nxt = sig[idx + 1].type if idx + 1 < len(sig) else tokenize.ENDMARKER
            if prev_sig in (None, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT) and \
                    nxt in (tokenize.NEWLINE, tokenize.ENDMARKER):
                prev_sig = ttype  # standalone string expression (docstring): skip
                skip_nl = True
                continue
            norm = "STR"
        elif ttype == tokenize.NUMBER:
            norm = "NUM"
        elif ttype == tokenize.NAME:
            prev_tok = sig[idx - 1].string if idx > 0 else ""
            if t.string in KEYWORDS or t.string in BUILTIN_NAMES or prev_tok == ".":
                norm = t.string
            else:
                norm = "ID" if rename else t.string
        elif ttype == tokenize.NEWLINE:
            if skip_nl:
                skip_nl = False
                prev_sig = ttype
                continue
            norm = ";"
        elif ttype == tokenize.INDENT:
            norm = "{"
        elif ttype == tokenize.DEDENT:
            norm = "}"
        elif ttype == getattr(tokenize, "FSTRING_START", -1):
            norm = "STR"
        elif ttype in (getattr(tokenize, "FSTRING_MIDDLE", -2), getattr(tokenize, "FSTRING_END", -3)):
            prev_sig = ttype
            continue
        else:
            norm = t.string
        out.append(CodeToken(norm, t.start[0]))
        prev_sig = ttype
    # drop a redundant ';' after a skipped docstring at the very start
    while out and out[0].norm == ";":
        out.pop(0)
    return out


class _Canon(ast.NodeTransformer):
    """Rename identifiers to v0, v1, ... in order of first appearance."""

    def __init__(self):
        self.names: dict[str, str] = {}

    def _n(self, name: str) -> str:
        if name in BUILTIN_NAMES:
            return name
        if name not in self.names:
            self.names[name] = f"v{len(self.names)}"
        return self.names[name]

    def visit_FunctionDef(self, node):
        node.name = "F"
        node.decorator_list = []
        node.returns = None
        if (node.body and isinstance(node.body[0], ast.Expr)
                and isinstance(getattr(node.body[0], "value", None), ast.Constant)
                and isinstance(node.body[0].value.value, str)):
            node.body = node.body[1:] or [ast.Pass()]
        self.generic_visit(node)
        return node

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_arg(self, node):
        node.arg = self._n(node.arg)
        node.annotation = None
        return node

    def visit_Name(self, node):
        node.id = self._n(node.id)
        return node

    def visit_Constant(self, node):
        if isinstance(node.value, str):
            return ast.copy_location(ast.Constant(value="S"), node)
        return node

    def visit_Expr(self, node):
        # drop standalone string expressions anywhere (stray docstrings)
        if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            return None
        self.generic_visit(node)
        return node


def function_hashes(src: str) -> list[tuple[int, str, int]]:
    """Canonical hash for every function: ``(hash, original_name, lineno)``.

    Returns an empty list if the source does not parse.
    """
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return []
    out = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            canon = _Canon().visit(copy.deepcopy(node))
            dumped = ast.dump(canon, annotate_fields=False, include_attributes=False)
            out.append((stable_hash(dumped), node.name, node.lineno))
    return out


def multiset_dice(a: list, b: list) -> float:
    ca, cb = Counter(a), Counter(b)
    total = sum(ca.values()) + sum(cb.values())
    if total == 0:
        return 0.0
    return 2.0 * sum((ca & cb).values()) / total


@dataclass
class CodeDoc:
    doc_id: str
    source: str
    tokens: list[CodeToken]
    fingerprints: list[tuple[int, int]]
    raw_shingle_set: set[int]
    funcs: list[tuple[int, str, int]]
    meta: dict = field(default_factory=dict)

    @property
    def fp_set(self) -> set[int]:
        return {h for h, _ in self.fingerprints}


class CodeFingerprinter:
    def __init__(self, k: int = 15, w: int = 4):
        if k < 1 or w < 1:
            raise ValueError("k and w must be >= 1")
        self.k, self.w = k, w

    def build(self, doc_id: str, source: str, meta: dict | None = None) -> CodeDoc:
        toks = normalized_code_tokens(source, rename=True)
        sh = shingles([t.norm for t in toks], self.k)
        fps = winnow(sh, self.w)
        raw = normalized_code_tokens(source, rename=False)
        # baseline: raw tokens incl. identifiers, plus comment words
        raw_words = [t.norm for t in raw]
        raw_set = {h for h, _ in shingles(raw_words, 5)}
        return CodeDoc(doc_id, source, toks, fps, raw_set, function_hashes(source), dict(meta or {}))

    @staticmethod
    def token_containment(a: CodeDoc, b: CodeDoc) -> float:
        return containment(a.fp_set, b.fp_set)

    @staticmethod
    def ast_function_dice(a: CodeDoc, b: CodeDoc) -> float:
        return multiset_dice([h for h, _, _ in a.funcs], [h for h, _, _ in b.funcs])

    @staticmethod
    def raw_jaccard(a: CodeDoc, b: CodeDoc) -> float:
        return jaccard(a.raw_shingle_set, b.raw_shingle_set)

    def matched_lines(self, a: CodeDoc, b: CodeDoc) -> tuple[set[int], set[int]]:
        """Original line numbers covered by shared token k-grams (for highlighting)."""
        def spans(doc):
            words = [t.norm for t in doc.tokens]
            m = {}
            for h, i in shingles(words, self.k):
                m.setdefault(h, []).append(i)
            return m
        sa, sb = spans(a), spans(b)
        shared = set(sa) & set(sb)
        la, lb = set(), set()
        for h in shared:
            for i in sa[h]:
                la.update(t.line for t in a.tokens[i:i + self.k])
            for j in sb[h]:
                lb.update(t.line for t in b.tokens[j:j + self.k])
        # whole matched functions also count
        ha = {h for h, _, _ in a.funcs}
        hb = {h for h, _, _ in b.funcs}
        common = ha & hb
        for doc, lines in ((a, la), (b, lb)):
            try:
                tree = ast.parse(doc.source)
            except SyntaxError:
                continue
            fmap = {(n.name, n.lineno): n for n in ast.walk(tree)
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
            for h, name, ln in doc.funcs:
                if h in common:
                    node = fmap[(name, ln)]
                    lines.update(range(node.lineno, (node.end_lineno or node.lineno) + 1))
        return la, lb
