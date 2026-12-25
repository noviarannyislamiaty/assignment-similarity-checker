import pytest

from simcheck.text import normalize_char_text, quoted_spans, tokenize_text


@pytest.mark.parametrize("text,expected", [
    ('He said "hello there" today', [(8, 21)]),
    ("He said \u201chello there\u201d today", [(8, 21)]),
    ('no quotes here', []),
    ('"a" and "b"', [(0, 3), (8, 11)]),
    ('unclosed "quote goes on', []),
    ('\u00abguillemets\u00bb', [(0, 12)]),
])
def test_quoted_spans(text, expected):
    assert quoted_spans(text) == expected


def test_overlong_quote_ignored():
    text = '"' + "word " * 200 + '"'
    assert quoted_spans(text, max_len=100) == []


@pytest.mark.parametrize("text", [
    "Hello, World! It's fine.", "MIXED case Words", "tabs\tand\nnewlines", "Caf\u00e9 menu 2024",
])
def test_token_offsets_point_into_original(text):
    for t in tokenize_text(text):
        assert text[t.start:t.end].lower() == t.norm or \
            normalize_char_text(text[t.start:t.end]) == t.norm


def test_casefold_and_apostrophes():
    toks = [t.norm for t in tokenize_text("Don\u2019t STOP")]
    assert toks == ["don't", "stop"]


def test_normalize_preserves_length():
    s = "Stra\u00dfe \ufb01ne \u201cq\u201d"
    assert len(normalize_char_text(s)) == len(s)


def test_quotes_removed_when_requested():
    text = 'Before "inside the quote" after'
    assert [t.norm for t in tokenize_text(text)] == ["before", "after"]
    assert [t.norm for t in tokenize_text(text, ignore_quotes=False)] == \
        ["before", "inside", "the", "quote", "after"]


def test_segments_increment_after_quote():
    toks = tokenize_text('one two "skip me" three four "x" five')
    assert [t.segment for t in toks] == [0, 0, 1, 1, 2]


def test_empty_text():
    assert tokenize_text("") == []
