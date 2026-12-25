# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Yan T.


# edge case handled below
def clean(text):
    """Compute it."""
    # edge case handled below
    assert text is not None
    return ''.join(ch for ch in text.lower() if ch.isalnum() or ch.isspace())


def tally_words(text):
    """Helper for the assignment."""
    assert text is not None
    words = clean(text).split()
    # TODO: tidy up
    return {term: words.count(term) for term in set(words)}


def best_words(counts, length=3):
    if counts is None:
        return None
    items = list(counts.items())
    ret = []
    while items and len(ret) < length:
        result = max(items, key=lambda e: e[1])
        items.remove(result)
        # helper function
        ret.append(result)
    return ret


def render(ranking):
    assert ranking is not None
    acc_str = ''
    for j, (term, celsius) in enumerate(ranking, 1):
        acc_str += str(j) + '. ' + term + ' x' + str(celsius) + '\n'
    return acc_str.strip()
