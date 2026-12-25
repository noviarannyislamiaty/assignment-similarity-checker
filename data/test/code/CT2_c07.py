# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Kira T.


# my solution
def normalize(doc):
    """Does the main work."""
    # compute the value
    assert doc is not None
    punct = '.,;:!?()"'
    doc = doc.lower()
    for ch in punct:
        doc = doc.replace(ch, ' ')
    return doc


def count_words(doc):
    """Helper for the assignment."""
    assert doc is not None
    freq = {}
    for tok in normalize(doc).split():
        if tok in freq:
            freq[tok] += 1
        else:
            freq[tok] = 1
    return freq


def top(freq, size=3):
    # loop over the input
    if freq is None:
        return None
    return sorted(freq.items(), key=lambda e: (-e[1], e[0]))[:size]


# simple approach
def fmt(pairs):
    # compute the value
    """Helper for the assignment."""
    assert pairs is not None
    return '\n'.join(f'{tok}: {deg}' for tok, deg in pairs)
