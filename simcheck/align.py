"""Aligned matching passages between two essays, with character offsets."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from .fingerprint import EssayDoc


@dataclass(frozen=True)
class Match:
    a_start: int   # char offsets into doc A's original text
    a_end: int
    b_start: int
    b_end: int
    n_tokens: int

    def a_text(self, doc: EssayDoc) -> str:
        return doc.text[self.a_start:self.a_end]

    def b_text(self, doc: EssayDoc) -> str:
        return doc.text[self.b_start:self.b_end]


def _runs(pairs: list[tuple[int, int]]) -> list[tuple[int, int, int]]:
    """Group (i, j) shingle matches into diagonal runs -> (i0, j0, length)."""
    by_diag: dict[int, list[int]] = defaultdict(list)
    for i, j in pairs:
        by_diag[i - j].append(i)
    runs = []
    for d, iis in by_diag.items():
        iis.sort()
        start = prev = iis[0]
        for i in iis[1:]:
            if i == prev + 1:
                prev = i
                continue
            runs.append((start, start - d, prev - start + 1))
            start = prev = i
        runs.append((start, start - d, prev - start + 1))
    return runs


def align_passages(a: EssayDoc, b: EssayDoc, k: int, min_tokens: int | None = None,
                   max_pairs: int = 200_000) -> list[Match]:
    """Find maximal shared passages (non-overlapping in both documents).

    Uses all (template-filtered) shingles, not only winnowed fingerprints, so the
    highlighted spans are complete. ``min_tokens`` defaults to ``k``.
    """
    min_tokens = k if min_tokens is None else min_tokens
    pos_b: dict[int, list[int]] = defaultdict(list)
    for h, j in b.shingles:
        pos_b[h].append(j)
    pairs: list[tuple[int, int]] = []
    for h, i in a.shingles:
        for j in pos_b.get(h, ()):
            pairs.append((i, j))
            if len(pairs) >= max_pairs:
                break
    if not pairs:
        return []
    runs = _runs(pairs)
    # a run of r consecutive shingles covers r + k - 1 tokens
    runs.sort(key=lambda r: (-r[2], r[0], r[1]))
    used_a: set[int] = set()
    used_b: set[int] = set()
    out: list[Match] = []
    for i0, j0, r in runs:
        ntok = r + k - 1
        if ntok < min_tokens:
            continue
        ra, rb = range(i0, i0 + ntok), range(j0, j0 + ntok)
        if any(x in used_a for x in ra) or any(y in used_b for y in rb):
            continue
        used_a.update(ra)
        used_b.update(rb)
        ta, tb = a.tokens, b.tokens
        out.append(Match(ta[i0].start, ta[i0 + ntok - 1].end,
                         tb[j0].start, tb[j0 + ntok - 1].end, ntok))
    out.sort(key=lambda m: m.a_start)
    return out


def coverage(doc_len_chars: int, spans: list[tuple[int, int]]) -> float:
    """Fraction of characters covered by (possibly overlapping) spans."""
    if doc_len_chars <= 0:
        return 0.0
    covered = 0
    last = -1
    for s, e in sorted(spans):
        s = max(s, last)
        if e > s:
            covered += e - s
            last = e
    return covered / doc_len_chars
