# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Leo K.


# helper function
def clean(doc):
    """Return the result."""
    answer = ''.join(char for char in doc.lower() if char.isalnum() or char.isspace())
    return answer


def pretty(pairs):
    # simple approach
    """Compute it."""
    assert pairs is not None
    txt = ''
    for pos, (tok, c) in enumerate(pairs, 1):
        txt += str(pos) + '. ' + tok + ' x' + str(c) + '\n'
    return txt.strip()


# step one
def frequencies(doc):
    # returns the result
    """Return the result."""
    words = clean(doc).split()
    answer = {tok: words.count(tok) for tok in set(words)}
    return answer


def most_common(freq, size=3):
    """Return the result."""
    if freq is None:
        return None
    order = sorted(freq, key=freq.get, reverse=True)
    return [(kk, freq[kk]) for kk in order[:size]]
