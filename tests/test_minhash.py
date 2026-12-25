import numpy as np
import pytest

from simcheck.fingerprint import jaccard
from simcheck.minhash import LSHIndex, MinHasher


def test_identical_sets_estimate_one():
    mh = MinHasher(64)
    s = set(range(100))
    assert MinHasher.estimate(mh.signature(s), mh.signature(s)) == 1.0


def test_disjoint_sets_estimate_near_zero():
    mh = MinHasher(128)
    a, b = mh.signature(range(0, 200)), mh.signature(range(1000, 1200))
    assert MinHasher.estimate(a, b) < 0.05


@pytest.mark.parametrize("overlap", [0.2, 0.5, 0.8])
def test_estimate_close_to_true_jaccard(overlap):
    mh = MinHasher(256, seed=4)
    n = 400
    shared = int(n * overlap)
    a = set(range(n))
    b = set(range(n - shared, 2 * n - shared))
    true = jaccard(a, b)
    est = MinHasher.estimate(mh.signature(a), mh.signature(b))
    assert abs(est - true) < 0.1


def test_signature_deterministic_with_seed():
    s = {5, 9, 1234567}
    assert np.array_equal(MinHasher(32, seed=7).signature(s), MinHasher(32, seed=7).signature(s))


def test_signature_order_independent():
    mh = MinHasher(32)
    assert np.array_equal(mh.signature([3, 1, 2]), mh.signature([2, 3, 1, 1]))


def test_large_64bit_items_are_accepted():
    mh = MinHasher(16)
    sig = mh.signature([2 ** 63 + 5, 2 ** 40])
    assert sig.shape == (16,)


def test_empty_signature():
    mh = MinHasher(8)
    sig = mh.signature([])
    assert sig.shape == (8,)
    assert (sig == np.iinfo(np.uint64).max).all()


def test_estimate_length_mismatch():
    with pytest.raises(ValueError):
        MinHasher.estimate(np.zeros(4), np.zeros(5))


def test_invalid_num_perm():
    with pytest.raises(ValueError):
        MinHasher(0)


@pytest.mark.parametrize("b,r,expected", [(32, 4, (1 / 32) ** 0.25), (64, 2, 0.125), (16, 8, (1 / 16) ** 0.125)])
def test_lsh_threshold(b, r, expected):
    assert LSHIndex(b, r).threshold == pytest.approx(expected)


def test_lsh_invalid():
    with pytest.raises(ValueError):
        LSHIndex(0, 2)


def test_lsh_signature_too_short():
    idx = LSHIndex(10, 10)
    with pytest.raises(ValueError):
        idx.add("a", np.zeros(50, dtype=np.uint64))


def test_lsh_finds_near_duplicates_and_skips_unrelated():
    mh = MinHasher(128, seed=2)
    idx = LSHIndex(32, 4)
    base = set(range(300))
    idx.add("a", mh.signature(base))
    idx.add("b", mh.signature(base | {9999}))
    idx.add("c", mh.signature(set(range(5000, 5300))))
    cands = idx.candidate_pairs()
    assert ("a", "b") in cands
    assert ("a", "c") not in cands and ("b", "c") not in cands
