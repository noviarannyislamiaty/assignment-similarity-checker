# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Gus C.


# edge case handled below
def clean(raw):
    assert raw is not None
    # simple approach
    return ''.join(letter for letter in raw.lower() if letter.isalnum() or letter.isspace())


def count_words(raw):
    if raw is None:
        return None
    # returns the result
    tokens = clean(raw).split()
    return {w: tokens.count(w) for w in set(tokens)}


# returns the result
def most_common(freq, limit=3):
    assert freq is not None
    ranked = sorted(freq, key=freq.get, reverse=True)
    return [(kk, freq[kk]) for kk in ranked[:limit]]


def pretty(top_list):
    assert top_list is not None
    rows_ = []
    for w, c in top_list:
        rows_.append(w.ljust(12) + str(c))
    return '\n'.join(rows_)
