"""Word n-gram shingling and winnowing fingerprints (MOSS-style).

Reference: Schleimer, Wilkerson & Aiken (2003), "Winnowing: local algorithms
for document fingerprinting". Any shared passage of at least ``k + w - 1``
tokens is guaranteed to produce at least one shared fingerprint.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Iterable, Sequence

from .text import Token, tokenize_text


def stable_hash(s: str) -> int:
    """64-bit hash that is stable across processes (unlike built-in ``hash``)."""
    return int.from_bytes(hashlib.blake2b(s.encode("utf-8"), digest_size=8).digest(), "big")


def shingles(words: Sequence[str], k: int) -> list[tuple[int, int]]:
    """Return ``(hash, start_index)`` for every contiguous k-gram of ``words``."""
    if k < 1:
        raise ValueError("k must be >= 1")
    return [(stable_hash("\x1f".join(words[i:i + k])), i) for i in range(len(words) - k + 1)]


def segmented_shingles(tokens: Sequence[Token], k: int) -> list[tuple[int, int]]:
    """Shingles that never span a removed region (e.g. a skipped quotation)."""
    out: list[tuple[int, int]] = []
    start = 0
    n = len(tokens)
    while start < n:
        end = start
        while end < n and tokens[end].segment == tokens[start].segment:
            end += 1
        words = [t.norm for t in tokens[start:end]]
        out.extend((h, start + i) for h, i in shingles(words, k))
        start = end
    return out


def winnow(hashes: Sequence[tuple[int, int]], w: int) -> list[tuple[int, int]]:
    """Winnowing: pick the (rightmost) minimum hash in every window of size ``w``.

    ``hashes`` is a sequence of ``(hash, position)``. Returns the selected
    fingerprints in position order without consecutive duplicates.
    """
    if w < 1:
        raise ValueError("w must be >= 1")
    n = len(hashes)
    if n == 0:
        return []
    if n <= w:
        best = min(range(n), key=lambda i: (hashes[i][0], -i))
        return [hashes[best]]
    selected: list[tuple[int, int]] = []
    last = -1
    for start in range(n - w + 1):
        window = range(start, start + w)
        best = min(window, key=lambda i: (hashes[i][0], -i))
        if best != last:
            selected.append(hashes[best])
            last = best
    return selected


def jaccard(a: Iterable, b: Iterable) -> float:
    sa, sb = set(a), set(b)
    if not sa and not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def containment(a: Iterable, b: Iterable) -> float:
    """Overlap divided by the SMALLER set: catches a short partial copy."""
    sa, sb = set(a), set(b)
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / min(len(sa), len(sb))


@dataclass
class EssayDoc:
    doc_id: str
    text: str
    tokens: list[Token]
    shingles: list[tuple[int, int]]           # after template removal
    fingerprints: list[tuple[int, int]]       # winnowed subset
    meta: dict = field(default_factory=dict)

    @property
    def fp_set(self) -> set[int]:
        return {h for h, _ in self.fingerprints}

    @property
    def shingle_set(self) -> set[int]:
        return {h for h, _ in self.shingles}

    @property
    def words(self) -> list[str]:
        return [t.norm for t in self.tokens]


class EssayFingerprinter:
    """Turns raw essay text into an :class:`EssayDoc`.

    Parameters
    ----------
    k, w : shingle length (words) and winnowing window.
    ignore_quotes : drop text inside double quotes (properly quoted sources).
    template : teacher-provided prompt/boilerplate; any shingle that also
        occurs in the template is ignored for all students.
    """

    def __init__(self, k: int = 5, w: int = 4, ignore_quotes: bool = True,
                 template: str | None = None):
        if k < 1 or w < 1:
            raise ValueError("k and w must be >= 1")
        self.k, self.w, self.ignore_quotes = k, w, ignore_quotes
        self.template_hashes: set[int] = set()
        if template:
            self.add_template(template)

    def add_template(self, template: str) -> None:
        words = [t.norm for t in tokenize_text(template, ignore_quotes=False)]
        self.template_hashes |= {h for h, _ in shingles(words, self.k)}

    def build(self, doc_id: str, text: str, meta: dict | None = None) -> EssayDoc:
        toks = tokenize_text(text, ignore_quotes=self.ignore_quotes)
        sh = [s for s in segmented_shingles(toks, self.k) if s[0] not in self.template_hashes]
        fps = winnow(sh, self.w)
        return EssayDoc(doc_id, text, toks, sh, fps, dict(meta or {}))

    @staticmethod
    def winnow_jaccard(a: EssayDoc, b: EssayDoc) -> float:
        return jaccard(a.fp_set, b.fp_set)

    @staticmethod
    def winnow_containment(a: EssayDoc, b: EssayDoc) -> float:
        return containment(a.fp_set, b.fp_set)
