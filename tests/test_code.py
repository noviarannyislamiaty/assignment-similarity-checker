import pytest

from simcheck.code import CodeFingerprinter, function_hashes, multiset_dice, normalized_code_tokens

ORIG = '''
def mean(xs):
    """Average of a list."""
    total = 0
    for x in xs:  # accumulate
        total += x
    return total / len(xs)


def top(d, n=3):
    return sorted(d.items(), key=lambda kv: -kv[1])[:n]
'''

RENAMED = '''
def average(values):
    """Compute it."""
    acc = 0
    # loop over everything
    for v in values:
        acc += v
    return acc / len(values)


def best(counts, k=3):
    return sorted(counts.items(), key=lambda p: -p[1])[:k]
'''

REORDERED = '''
# my solution
def best(counts, k=3):
    return sorted(counts.items(), key=lambda p: -p[1])[:k]


def average(values):
    acc = 0
    for v in values:
        acc += v
    return acc / len(values)
'''

DIFFERENT = '''
def mean(xs):
    return sum(xs) / len(xs) if xs else 0.0


def top(d, n=3):
    keys = sorted(d, key=d.get, reverse=True)
    return [(k, d[k]) for k in keys[:n]]
'''


def norm(src):
    return [t.norm for t in normalized_code_tokens(src)]


def test_renaming_gives_identical_token_stream():
    assert norm(ORIG) == norm(RENAMED)


def test_comments_and_docstrings_removed():
    toks = norm(ORIG)
    assert "STR" not in toks
    assert all(not t.startswith("#") for t in toks)


def test_builtins_and_keywords_kept():
    toks = norm(ORIG)
    for kw in ("def", "for", "in", "return", "len", "sorted", "lambda"):
        assert kw in toks


def test_attribute_names_kept():
    assert "items" in norm(ORIG)


def test_identifiers_mapped_to_ID():
    toks = norm("alpha = beta + 1")
    assert toks[:4] == ["ID", "=", "ID", "+"]
    assert "NUM" in toks


def test_rename_false_keeps_names():
    toks = [t.norm for t in normalized_code_tokens("alpha = beta", rename=False)]
    assert "alpha" in toks and "beta" in toks


def test_string_literal_in_expression_is_STR():
    assert "STR" in norm("x = 'hello'\n")


def test_line_numbers_are_original():
    toks = normalized_code_tokens("a = 1\n\n# c\nb = 2\n")
    assert {t.line for t in toks if t.norm == "ID"} == {1, 4}


def test_untokenizable_source_falls_back():
    toks = normalized_code_tokens('def f(:\n    """unterminated')
    assert len(toks) > 0


def test_fstring_tokens():
    toks = norm("name = 'x'\nprint(f'hi {name}!')\n")
    assert "print" in toks and "STR" in toks


def test_function_hashes_invariant_to_rename_and_order():
    h1 = sorted(h for h, _, _ in function_hashes(ORIG))
    h2 = sorted(h for h, _, _ in function_hashes(RENAMED))
    h3 = sorted(h for h, _, _ in function_hashes(REORDERED))
    assert h1 == h2 == h3


def test_function_hashes_differ_for_different_algorithms():
    h1 = {h for h, _, _ in function_hashes(ORIG)}
    h2 = {h for h, _, _ in function_hashes(DIFFERENT)}
    assert not (h1 & h2)


def test_function_hashes_syntax_error():
    assert function_hashes("def broken(:\n") == []


def test_function_hashes_include_names_and_lines():
    hs = function_hashes(ORIG)
    assert [(n, ln) for _, n, ln in hs] == [("mean", 2), ("top", 10)]


def test_methods_and_async_functions_found():
    src = "class A:\n    def m(self):\n        return 1\n\nasync def g(x):\n    return x\n"
    assert {n for _, n, _ in function_hashes(src)} == {"m", "g"}


def test_string_constants_blanked_in_ast():
    a = "def f(x):\n    return 'Grade: ' + x\n"
    b = "def g(y):\n    return 'Score is ' + y\n"
    assert function_hashes(a)[0][0] == function_hashes(b)[0][0]


def test_numbers_kept_in_ast():
    a = "def f(x):\n    return x * 9 / 5 + 32\n"
    b = "def f(x):\n    return x * 9 / 5 + 31\n"
    assert function_hashes(a)[0][0] != function_hashes(b)[0][0]


@pytest.mark.parametrize("a,b,expected", [
    ([1, 2], [1, 2], 1.0), ([1, 2], [3, 4], 0.0), ([1, 1, 2], [1, 2, 2], 2 * 2 / 6), ([], [], 0.0),
    ([1, 2, 3, 4], [1, 2], 2 * 2 / 6),
])
def test_multiset_dice(a, b, expected):
    assert multiset_dice(a, b) == pytest.approx(expected)


@pytest.fixture
def cf():
    return CodeFingerprinter(k=8, w=3)


def test_scores_renamed_copy_high(cf):
    a, b = cf.build("a", ORIG), cf.build("b", RENAMED)
    assert cf.token_containment(a, b) == 1.0
    assert cf.ast_function_dice(a, b) == 1.0
    assert cf.raw_jaccard(a, b) < 0.5


def test_scores_reordered_copy_high(cf):
    a, b = cf.build("a", ORIG), cf.build("b", REORDERED)
    assert cf.token_containment(a, b) > 0.8
    assert cf.ast_function_dice(a, b) == 1.0


def test_scores_independent_lower(cf):
    a, b = cf.build("a", ORIG), cf.build("b", DIFFERENT)
    assert cf.ast_function_dice(a, b) == 0.0
    assert cf.token_containment(a, b) < cf.token_containment(a, cf.build("c", RENAMED))


def test_matched_lines_cover_copied_function(cf):
    a, b = cf.build("a", ORIG), cf.build("b", REORDERED)
    la, lb = cf.matched_lines(a, b)
    assert {2, 3, 4, 5, 6, 7} <= la
    assert set(range(8, 13)) <= lb


def test_invalid_params():
    with pytest.raises(ValueError):
        CodeFingerprinter(k=0)
