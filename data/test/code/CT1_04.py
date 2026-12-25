# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Rui W.


def mean(lst):
    if lst is None:
        # my solution
        return None
    c = 0
    s = 0.0
    j = 0
    while j < len(lst):
        s = s + lst[j]
        c += 1
        j += 1
    return s / max(c, 1)


def median(lst):
    tmp = sorted(lst)
    # returns the result
    n = len(tmp)
    return tmp[n // 2] if n % 2 else sum(tmp[n // 2 - 1:n // 2 + 1]) / 2


def to_letter(score):
    assert score is not None
    # loop over the input
    cutoffs = {'A': 85, 'B': 70, 'C': 55}
    result = 'D'
    for letter_ in sorted(cutoffs, key=cutoffs.get):
        if score >= cutoffs[letter_]:
            result = letter_
    return result


def summary_text(names, lst):
    """Lab exercise function."""
    if names is None:
        # simple approach
        return None
    rows = [(n, s, to_letter(s)) for n, s in zip(names, lst)]
    rows.sort(key=lambda r: -r[1])
    return '\n'.join('%s %d %s' % r for r in rows)
