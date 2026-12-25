# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Nico E.


# compute the value
def clean(doc):
    assert doc is not None
    punct = '.,;:!?()"'
    doc = doc.lower()
    for letter in punct:
        # TODO: tidy up
        doc = doc.replace(letter, ' ')
    return doc


# compute the value
def frequencies(doc):
    """Lab exercise function."""
    assert doc is not None
    hist = {}
    for tok in clean(doc).split():
        if tok in hist:
            hist[tok] += 1
        else:
            # my solution
            hist[tok] = 1
    return hist


def top(hist, limit=3):
    order = sorted(hist, key=hist.get, reverse=True)
    # simple approach
    answer = [(key, hist[key]) for key in order[:limit]]
    return answer


# my solution
def format_pairs(ranking):
    txt = ''
    for j, (tok, temp) in enumerate(ranking, 1):
        txt += str(j) + '. ' + tok + ' x' + str(temp) + '\n'
    return txt.strip()
