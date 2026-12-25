import random

import pytest

from simcheck.fingerprint import (EssayFingerprinter, containment, jaccard, segmented_shingles, shingles,
                                  stable_hash, winnow)
from simcheck.text import tokenize_text


def test_stable_hash_is_deterministic_and_64bit():
    assert stable_hash("abc") == stable_hash("abc")
    assert stable_hash("abc") != stable_hash("abd")
    assert 0 <= stable_hash("x") < 2 ** 64


@pytest.mark.parametrize("n,k", [(10, 3), (5, 5), (4, 5), (1, 1), (0, 2)])
def test_shingle_count(n, k):
    words = [f"w{i}" for i in range(n)]
    assert len(shingles(words, k)) == max(0, n - k + 1)


def test_shingle_positions():
    sh = shingles(list("abcde"), 2)
    assert [p for _, p in sh] == [0, 1, 2, 3]


def test_shingle_invalid_k():
    with pytest.raises(ValueError):
        shingles(["a"], 0)


def test_winnow_invalid_w():
    with pytest.raises(ValueError):
        winnow([(1, 0)], 0)


def test_winnow_empty_and_short():
    assert winnow([], 4) == []
    assert winnow([(5, 0), (3, 1)], 4) == [(3, 1)]


def test_winnow_picks_window_minima():
    hs = [(h, i) for i, h in enumerate([77, 74, 42, 17, 98, 50, 17, 98, 8, 88, 67, 39, 77, 74, 42, 17, 98])]
    fps = winnow(hs, 4)
    # classic example from Schleimer et al. (2003)
    assert [h for h, _ in fps] == [17, 17, 8, 39, 17]


def test_winnow_density_bound():
    rng = random.Random(0)
    hs = [(rng.getrandbits(32), i) for i in range(1000)]
    fps = winnow(hs, 4)
    assert 300 < len(fps) < 600  # expected density about 2/(w+1) = 0.4


@pytest.mark.parametrize("seed", range(8))
def test_winnow_guarantee_shared_passage(seed):
    """Any shared run of >= k + w - 1 words must share at least one fingerprint."""
    rng = random.Random(seed)
    k, w = 5, 4
    vocab = [f"v{i}" for i in range(500)]
    shared = [rng.choice(vocab) for _ in range(k + w - 1)]
    a = [rng.choice(vocab) for _ in range(40)] + shared + [rng.choice(vocab) for _ in range(30)]
    b = [rng.choice(vocab) for _ in range(25)] + shared + [rng.choice(vocab) for _ in range(50)]
    fa = {h for h, _ in winnow(shingles(a, k), w)}
    fb = {h for h, _ in winnow(shingles(b, k), w)}
    assert fa & fb


@pytest.mark.parametrize("a,b,j,c", [
    ({1, 2, 3}, {1, 2, 3}, 1.0, 1.0),
    ({1, 2}, {3, 4}, 0.0, 0.0),
    ({1, 2, 3, 4}, {1, 2}, 0.5, 1.0),
    (set(), set(), 0.0, 0.0),
    ({1}, set(), 0.0, 0.0),
])
def test_jaccard_containment(a, b, j, c):
    assert jaccard(a, b) == pytest.approx(j)
    assert containment(a, b) == pytest.approx(c)


def test_containment_symmetric():
    assert containment({1, 2, 3}, {2, 3, 4, 5, 6}) == containment({2, 3, 4, 5, 6}, {1, 2, 3})


def test_fingerprinter_invalid_params():
    with pytest.raises(ValueError):
        EssayFingerprinter(k=0)


TEXT = ("The quick brown fox jumps over the lazy dog while the farmer watches from the old "
        "wooden fence near the river bank on a sunny afternoon in late spring")


def test_identical_documents_score_one():
    fp = EssayFingerprinter()
    a, b = fp.build("a", TEXT), fp.build("b", TEXT)
    assert fp.winnow_jaccard(a, b) == 1.0
    assert fp.winnow_containment(a, b) == 1.0


def test_case_and_punctuation_invariance():
    fp = EssayFingerprinter()
    a = fp.build("a", TEXT)
    b = fp.build("b", TEXT.upper().replace(" ", " ,  "))
    assert fp.winnow_jaccard(a, b) == 1.0


def test_template_shingles_are_ignored():
    template = "Assignment two: discuss the impact of rivers on farming communities in your region"
    s1 = template + " Rivers bring water. My grandmother grew rice beside a wide brown river every year."
    s2 = template + " Cities depend on trains. Commuters spend long hours waiting at cold stations."
    plain = EssayFingerprinter()
    filt = EssayFingerprinter(template=template)
    assert plain.winnow_containment(plain.build("1", s1), plain.build("2", s2)) > 0.3
    assert filt.winnow_containment(filt.build("1", s1), filt.build("2", s2)) == 0.0


def test_add_template_accumulates():
    fp = EssayFingerprinter(k=3)
    fp.add_template("one two three four")
    n1 = len(fp.template_hashes)
    fp.add_template("five six seven eight")
    assert len(fp.template_hashes) == n1 + 2


def test_quoted_text_ignored_between_students():
    q = '"A town that makes its own power writes its own future for many years to come"'
    s1 = f"Solar panels lower bills for families. As one author wrote, {q}. Farmers agree with this."
    s2 = f"Buses should run at night. The reading says {q}. Drivers want better pay."
    fp = EssayFingerprinter()
    assert fp.winnow_containment(fp.build("1", s1), fp.build("2", s2)) == 0.0
    raw = EssayFingerprinter(ignore_quotes=False)
    assert raw.winnow_containment(raw.build("1", s1), raw.build("2", s2)) > 0.3


def test_segmented_shingles_do_not_cross_quotes():
    toks = tokenize_text('a b c "zzz" d e f')
    sh = segmented_shingles(toks, 3)
    assert [p for _, p in sh] == [0, 3]


def test_meta_is_copied():
    meta = {"x": 1}
    d = EssayFingerprinter().build("a", TEXT, meta)
    meta["x"] = 2
    assert d.meta == {"x": 1}


def test_partial_copy_containment_beats_jaccard():
    fp = EssayFingerprinter()
    rng = random.Random(3)
    vocab = [f"word{i}" for i in range(300)]
    base = " ".join(rng.choice(vocab) for _ in range(200))
    part = " ".join(base.split()[:60]) + " " + " ".join(rng.choice(vocab) for _ in range(20))
    a, b = fp.build("a", base), fp.build("b", part)
    assert fp.winnow_containment(a, b) > 0.6
    assert fp.winnow_jaccard(a, b) < 0.4
