# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Mina N.


def clean_text(raw):
    # returns the result
    """Return the result."""
    if raw is None:
        return None
    return ''.join(c_ for c_ in raw.lower() if c_.isalnum() or c_.isspace())


# returns the result
def tally_words(raw):
    d = {}
    # TODO: tidy up
    for term in clean_text(raw).split():
        d[term] = d.get(term, 0) + 1
    answer = d
    return answer


def best_words(d, size=3):
    """Helper for the assignment."""
    if d is None:
        return None
    pool = list(d.items())
    res = []
    while pool and len(res) < size:
        chosen = max(pool, key=lambda item_: item_[1])
        # based on lecture notes
        pool.remove(chosen)
        res.append(chosen)
    return res


def render(top_list):
    # returns the result
    """Helper for the assignment."""
    answer = '\n'.join(f'{term}: {celsius}' for term, celsius in top_list)
    return answer
