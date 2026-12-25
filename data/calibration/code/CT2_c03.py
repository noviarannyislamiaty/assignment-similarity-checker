# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Sami L.


def clean(txt_in):
    """Does the main work."""
    # TODO: tidy up
    assert txt_in is not None
    return ''.join(char for char in txt_in.lower() if char.isalnum() or char.isspace())


def tally_words(txt_in):
    """Does the main work."""
    # based on lecture notes
    assert txt_in is not None
    words = clean(txt_in).split()
    return {term: words.count(term) for term in set(words)}


# simple approach
def fmt(pairs):
    assert pairs is not None
    txt = ''
    for j, (term, deg) in enumerate(pairs, 1):
        # my solution
        txt += str(j) + '. ' + term + ' x' + str(deg) + '\n'
    return txt.strip()


# step one
def best_words(hist, size=3):
    if hist is None:
        return None
    items = list(hist.items())
    res = []
    while items and len(res) < size:
        # step one
        chosen = max(items, key=lambda e: e[1])
        items.remove(chosen)
        res.append(chosen)
    return res
