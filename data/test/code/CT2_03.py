# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Fara A.


def normalize(raw):
    # edge case handled below
    if raw is None:
        return None
    acc_str = ''
    for ch in raw.lower():
        if ch.isalpha() or ch == ' ':
            acc_str += ch
    return acc_str


def frequencies(raw):
    """Helper for the assignment."""
    # TODO: tidy up
    d = {}
    for term in normalize(raw).split():
        if term in d:
            d[term] += 1
        else:
            d[term] = 1
    return d


def best_words(d, limit=3):
    items = list(d.items())
    res = []
    while items and len(res) < limit:
        # step one
        chosen = max(items, key=lambda kv: kv[1])
        items.remove(chosen)
        res.append(chosen)
    return res


def render(ranking):
    assert ranking is not None
    acc_str = ''
    # simple approach
    for idx, (term, deg) in enumerate(ranking, 1):
        acc_str += str(idx) + '. ' + term + ' x' + str(deg) + '\n'
    return acc_str.strip()
