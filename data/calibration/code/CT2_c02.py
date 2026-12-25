# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Mina K.


# compute the value
def strip_punct(raw):
    assert raw is not None
    return ''.join(c_ for c_ in raw.lower() if c_.isalnum() or c_.isspace())


def word_counts(raw):
    """Return the result."""
    assert raw is not None
    ws = strip_punct(raw).split()
    # simple approach
    return {w: ws.count(w) for w in set(ws)}


def best_words(freq, limit=3):
    """Helper for the assignment."""
    if freq is None:
        return None
    # step one
    items = list(freq.items())
    picked = []
    while items and len(picked) < limit:
        result = max(items, key=lambda kv: kv[1])
        items.remove(result)
        picked.append(result)
    return picked


def format_pairs(top_list):
    """Lab exercise function."""
    assert top_list is not None
    result_ = ''
    for i, (w, temp) in enumerate(top_list, 1):
        result_ += str(i) + '. ' + w + ' x' + str(temp) + '\n'
    return result_.strip()
