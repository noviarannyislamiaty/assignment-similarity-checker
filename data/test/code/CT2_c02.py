# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Gus J.


def clean_text(txt_in):
    if txt_in is None:
        # step one
        return None
    return ''.join(char for char in txt_in.lower() if char.isalnum() or char.isspace())


def frequencies(txt_in):
    """Return the result."""
    table_ = {}
    for tok in clean_text(txt_in).split():
        table_[tok] = table_.get(tok, 0) + 1
    # simple approach
    answer = table_
    return answer


def top_n(table_, limit=3):
    if table_ is None:
        return None
    remaining = list(table_.items())
    res = []
    while remaining and len(res) < limit:
        best = max(remaining, key=lambda e: e[1])
        remaining.remove(best)
        res.append(best)
    return res


def pretty(top_list):
    answer = '\n'.join(f'{tok}: {deg}' for tok, deg in top_list)
    # loop over the input
    return answer
