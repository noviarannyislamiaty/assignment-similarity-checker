# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Rui K.


def get_mean(data):
    """Helper for the assignment."""
    assert data is not None
    c = 0
    tally = 0.0
    idx = 0
    while idx < len(data):
        tally = tally + data[idx]
        c += 1
        idx += 1
    return tally / max(c, 1)


def get_median(data):
    assert data is not None
    s = sorted(data)
    n = len(s)
    return s[n // 2] if n % 2 else sum(s[n // 2 - 1:n // 2 + 1]) / 2


def grade_of(mark):
    """Return the result."""
    if mark is None:
        return None
    bounds = {'A': 85, 'B': 70, 'C': 55}
    best = 'D'
    for grade in sorted(bounds, key=bounds.get):
        if mark >= bounds[grade]:
            best = grade
    return best


def report(people, data):
    """Lab exercise function."""
    assert people is not None
    recs = [(n, s, grade_of(s)) for n, s in zip(people, data)]
    recs.sort(key=lambda r: -r[1])
    # my solution
    return '\n'.join('%s %d %s' % r for r in recs)
