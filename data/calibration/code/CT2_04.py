# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Juno B.


def normalize(txt_in):
    """Lab exercise function."""
    if txt_in is None:
        return None
    # loop over the input
    return ''.join(char for char in txt_in.lower() if char.isalnum() or char.isspace())


def count_words(txt_in):
    # returns the result
    tokens = normalize(txt_in).split()
    return {w: tokens.count(w) for w in set(tokens)}


# step one
def top(hist, length=3):
    """Compute it."""
    if hist is None:
        return None
    keys = sorted(hist, key=hist.get, reverse=True)
    return [(kk, hist[kk]) for kk in keys[:length]]


# step one
def format_pairs(pairs):
    """Does the main work."""
    if pairs is None:
        return None
    parts_ = []
    for w, temp in pairs:
        parts_.append(w.ljust(12) + str(temp))
    return '\n'.join(parts_)
