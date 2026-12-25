import pytest

from simcheck.align import Match, _runs, align_passages, coverage
from simcheck.fingerprint import EssayFingerprinter

SHARED = ("the community garden on maple street turned an empty parking lot into a place where "
          "children learn how tomatoes grow")
A = "My essay begins with a personal story about my uncle. " + SHARED + ". Then I discuss costs."
B = "Buses are often late in winter. Also, " + SHARED.upper() + "! I end with a short summary."


@pytest.fixture
def docs():
    fp = EssayFingerprinter(k=5, w=4)
    return fp, fp.build("A", A), fp.build("B", B)


def test_finds_single_shared_passage(docs):
    fp, a, b = docs
    ms = align_passages(a, b, k=5)
    assert len(ms) == 1
    m = ms[0]
    assert m.a_text(a).lower() == SHARED
    assert m.b_text(b).lower() == SHARED
    assert m.n_tokens == len(SHARED.split())


def test_offsets_are_exact(docs):
    _, a, b = docs
    m = align_passages(a, b, k=5)[0]
    assert m.a_start == A.index(SHARED)
    assert m.b_start == B.index(SHARED.upper())


def test_no_match_for_unrelated():
    fp = EssayFingerprinter()
    a = fp.build("a", "one two three four five six seven eight nine ten")
    b = fp.build("b", "alpha beta gamma delta epsilon zeta eta theta iota kappa")
    assert align_passages(a, b, k=5) == []


def test_min_tokens_filter(docs):
    _, a, b = docs
    assert align_passages(a, b, k=5, min_tokens=100) == []


def test_matches_do_not_overlap():
    fp = EssayFingerprinter(k=3, w=2)
    t = "red green blue red green blue red green blue yellow"
    a, b = fp.build("a", t), fp.build("b", t)
    ms = align_passages(a, b, k=3)
    spans = sorted((m.a_start, m.a_end) for m in ms)
    for (s1, e1), (s2, e2) in zip(spans, spans[1:]):
        assert e1 <= s2


def test_multiple_passages_sorted_by_position():
    fp = EssayFingerprinter(k=4, w=2)
    p1 = "solar panels reduce monthly bills for families"
    p2 = "the town council voted to fund battery storage"
    a = fp.build("a", f"{p1}. filler words here and there. {p2}.")
    b = fp.build("b", f"{p2}. completely different middle part now. {p1}.")
    ms = align_passages(a, b, k=4)
    assert len(ms) == 2
    assert ms[0].a_start < ms[1].a_start


def test_runs_grouping():
    pairs = [(0, 10), (1, 11), (2, 12), (5, 3)]
    runs = sorted(_runs(pairs))
    assert runs == [(0, 10, 3), (5, 3, 1)]


@pytest.mark.parametrize("n,spans,expected", [
    (100, [(0, 50)], 0.5),
    (100, [(0, 50), (25, 75)], 0.75),
    (100, [], 0.0),
    (0, [(0, 1)], 0.0),
    (10, [(0, 10), (2, 3)], 1.0),
])
def test_coverage(n, spans, expected):
    assert coverage(n, spans) == pytest.approx(expected)


def test_match_is_frozen():
    m = Match(0, 1, 0, 1, 1)
    with pytest.raises(Exception):
        m.a_start = 5
