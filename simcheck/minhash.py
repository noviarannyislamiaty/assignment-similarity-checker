"""MinHash signatures and LSH banding for scaling to large classes."""
from __future__ import annotations

from collections import defaultdict
from itertools import combinations
from typing import Iterable

import numpy as np



def _mix64(x: np.ndarray) -> np.ndarray:
    """splitmix64 finaliser: decorrelates structured inputs (e.g. small integers)."""
    x = x.astype(np.uint64, copy=True)
    x += np.uint64(0x9E3779B97F4A7C15)   # so that 0 does not map to 0
    x ^= x >> np.uint64(30)
    x *= np.uint64(0xBF58476D1CE4E5B9)
    x ^= x >> np.uint64(27)
    x *= np.uint64(0x94D049BB133111EB)
    x ^= x >> np.uint64(31)
    return x


class MinHasher:
    """MinHash with ``num_perm`` independent seeded 64-bit hash functions.

    h_i(x) = splitmix64(x XOR seed_i). (A plain ``(a*x + b) mod p`` family with
    32-bit ``a`` was tried first and gave strongly correlated permutations;
    the unit tests check estimation error against the true Jaccard.)
    """

    def __init__(self, num_perm: int = 128, seed: int = 1):
        if num_perm < 1:
            raise ValueError("num_perm must be >= 1")
        rng = np.random.default_rng(seed)
        self.num_perm = num_perm
        self.seeds = rng.integers(0, np.iinfo(np.int64).max, size=num_perm, dtype=np.int64).astype(np.uint64)

    def signature(self, items: Iterable[int]) -> np.ndarray:
        raw = np.fromiter((int(x) & 0xFFFFFFFFFFFFFFFF for x in set(items)), dtype=np.uint64)
        if raw.size == 0:
            return np.full(self.num_perm, np.iinfo(np.uint64).max, dtype=np.uint64)
        return _mix64(raw[None, :] ^ self.seeds[:, None]).min(axis=1)

    @staticmethod
    def estimate(sig_a: np.ndarray, sig_b: np.ndarray) -> float:
        if sig_a.shape != sig_b.shape:
            raise ValueError("signature lengths differ")
        return float(np.mean(sig_a == sig_b))


class LSHIndex:
    """Band the signature into ``bands`` x ``rows``; same band bucket => candidate."""

    def __init__(self, bands: int, rows: int):
        if bands < 1 or rows < 1:
            raise ValueError("bands and rows must be >= 1")
        self.bands, self.rows = bands, rows
        self.buckets: list[dict] = [defaultdict(list) for _ in range(bands)]
        self.keys: list[str] = []

    @property
    def threshold(self) -> float:
        """Approximate Jaccard at which a pair becomes a candidate with p=0.5."""
        return (1.0 / self.bands) ** (1.0 / self.rows)

    def add(self, key: str, sig: np.ndarray) -> None:
        if len(sig) < self.bands * self.rows:
            raise ValueError("signature too short for bands*rows")
        self.keys.append(key)
        for bi in range(self.bands):
            band = tuple(int(x) for x in sig[bi * self.rows:(bi + 1) * self.rows])
            self.buckets[bi][band].append(key)

    def candidate_pairs(self) -> set[tuple[str, str]]:
        out: set[tuple[str, str]] = set()
        for table in self.buckets:
            for members in table.values():
                if len(members) > 1:
                    for x, y in combinations(sorted(set(members)), 2):
                        out.add((x, y))
        return out
