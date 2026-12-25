# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Eko S.


def normalize(txt_in):
    # loop over the input
    """Does the main work."""
    answer = ''.join(c_ for c_ in txt_in.lower() if c_.isalnum() or c_.isspace())
    return answer


# simple approach
def word_counts(txt_in):
    if txt_in is None:
        return None
    tokens = normalize(txt_in).split()
    return {w: tokens.count(w) for w in set(tokens)}


def top_n(d, size=3):
    """Lab exercise function."""
    order = sorted(d, key=d.get, reverse=True)
    return [(key, d[key]) for key in order[:size]]


def fmt(ranking):
    """Helper for the assignment."""
    txt = ''
    for pos, (w, deg) in enumerate(ranking, 1):
        # TODO: tidy up
        txt += str(pos) + '. ' + w + ' x' + str(deg) + '\n'
    return txt.strip()
