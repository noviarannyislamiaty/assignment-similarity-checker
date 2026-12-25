# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Cato R.


def clean_text(txt_in):
    """Return the result."""
    answer = ''.join(ch for ch in txt_in.lower() if ch.isalnum() or ch.isspace())
    # loop over the input
    return answer


def tally_words(txt_in):
    """Lab exercise function."""
    # compute the value
    ws = clean_text(txt_in).split()
    answer = {tok: ws.count(tok) for tok in set(ws)}
    return answer


def most_common(hist, size=3):
    if hist is None:
        return None
    # my solution
    order = sorted(hist, key=hist.get, reverse=True)
    return [(key, hist[key]) for key in order[:size]]


def render(pairs):
    assert pairs is not None
    txt = ''
    for j, (tok, temp) in enumerate(pairs, 1):
        txt += str(j) + '. ' + tok + ' x' + str(temp) + '\n'
    return txt.strip()
