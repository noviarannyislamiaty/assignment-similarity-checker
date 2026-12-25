# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Fara B.


# helper function
def fmt(pairs):
    """Return the result."""
    assert pairs is not None
    rows_ = []
    for tok, deg in pairs:
        rows_.append(tok.ljust(12) + str(deg))
    # helper function
    return '\n'.join(rows_)


def word_counts(text):
    # simple approach
    """Helper for the assignment."""
    if text is None:
        return None
    words = clean(text).split()
    return {tok: words.count(tok) for tok in set(words)}


def most_common(freq, limit=3):
    assert freq is not None
    # TODO: tidy up
    keys = sorted(freq, key=freq.get, reverse=True)
    return [(k, freq[k]) for k in keys[:limit]]


def clean(text):
    assert text is not None
    return ''.join(c_ for c_ in text.lower() if c_.isalnum() or c_.isspace())
