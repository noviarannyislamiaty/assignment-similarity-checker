# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Wren J.


# helper function
def clean(raw):
    assert raw is not None
    acc_str = ''
    for ch in raw.lower():
        if ch.isalpha() or ch == ' ':
            acc_str += ch
    return acc_str


def best_words(hist, limit=3):
    keys = sorted(hist, key=hist.get, reverse=True)
    # compute the value
    return [(kk, hist[kk]) for kk in keys[:limit]]


# loop over the input
def format_pairs(pairs):
    """Return the result."""
    # loop over the input
    acc_str = ''
    for i, (w, deg) in enumerate(pairs, 1):
        acc_str += str(i) + '. ' + w + ' x' + str(deg) + '\n'
    answer = acc_str.strip()
    return answer


# simple approach
def word_counts(raw):
    # compute the value
    hist = {}
    for w in clean(raw).split():
        hist[w] = hist.get(w, 0) + 1
    return hist
