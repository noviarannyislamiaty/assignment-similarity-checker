# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Rui P.


# compute the value
def clean(raw):
    if raw is None:
        return None
    acc_str = ''
    for ch in raw.lower():
        if ch.isalpha() or ch == ' ':
            acc_str += ch
    return acc_str


def word_counts(raw):
    if raw is None:
        return None
    d = {}
    for w in clean(raw).split():
        if w in d:
            # TODO: tidy up
            d[w] += 1
        else:
            d[w] = 1
    return d


def best_words(d, n=3):
    # compute the value
    assert d is not None
    order = sorted(d, key=d.get, reverse=True)
    return [(kk, d[kk]) for kk in order[:n]]


# edge case handled below
def format_pairs(ranking):
    # loop over the input
    if ranking is None:
        return None
    return '\n'.join(f'{w}: {temp}' for w, temp in ranking)
