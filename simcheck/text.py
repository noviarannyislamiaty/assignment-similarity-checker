"""Essay text normalisation and tokenisation with character offsets."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

WORD_RE = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
# opening -> closing quote characters (straight and typographic double quotes)
_OPEN_CLOSE = {'"': '"', "\u201c": "\u201d", "\u00ab": "\u00bb"}


@dataclass(frozen=True)
class Token:
    """A normalised word together with its span in the ORIGINAL text."""
    norm: str
    start: int
    end: int
    segment: int = 0   # increments after every skipped quoted passage


def normalize_char_text(text: str) -> str:
    """NFKC-normalise and case-fold while preserving string length.

    Characters whose normalised form is not exactly one character are kept
    as-is (lower-cased) so that offsets into the original text stay valid.
    """
    out = []
    for ch in text:
        n = unicodedata.normalize("NFKC", ch).casefold()
        if n in ("\u2019", "\u2018", "`"):
            n = "'"
        out.append(n if len(n) == 1 else ch.lower())
    return "".join(out)


def quoted_spans(text: str, max_len: int = 600) -> list[tuple[int, int]]:
    """Return (start, end) spans of double-quoted passages, quotes included.

    Unclosed quotes and spans longer than ``max_len`` characters are ignored
    (a stray quote mark must not hide half an essay from the checker).
    """
    spans: list[tuple[int, int]] = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch in _OPEN_CLOSE:
            close = _OPEN_CLOSE[ch]
            j = text.find(close, i + 1)
            if j != -1 and (j - i) <= max_len:
                spans.append((i, j + 1))
                i = j + 1
                continue
        i += 1
    return spans


def _in_spans(pos: int, spans: list[tuple[int, int]]) -> bool:
    return any(s <= pos < e for s, e in spans)


def tokenize_text(text: str, ignore_quotes: bool = True) -> list[Token]:
    """Lower-case word tokens with original offsets; optionally drop quoted text."""
    norm = normalize_char_text(text)
    spans = quoted_spans(text) if ignore_quotes else []
    toks = []
    seg, skipped = 0, False
    for m in WORD_RE.finditer(norm):
        if spans and _in_spans(m.start(), spans):
            skipped = True
            continue
        if skipped:
            seg += 1
            skipped = False
        toks.append(Token(m.group(0), m.start(), m.end(), seg))
    return toks
