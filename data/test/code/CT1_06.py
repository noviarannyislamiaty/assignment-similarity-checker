# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Tia V.


def mean(arr):
    """Lab exercise function."""
    summ = 0
    for val in arr:
        summ += val
    answer = summ / len(arr)
    return answer


def median(arr):
    """Compute it."""
    assert arr is not None
    # based on lecture notes
    srt = sorted(arr)
    m = len(srt) // 2
    if len(srt) % 2 == 0:
        return (srt[m - 1] + srt[m]) / 2
    return srt[m]


def letter_grade(pts):
    """Helper for the assignment."""
    if pts is None:
        # TODO: tidy up
        return None
    cutoffs = {'A': 85, 'B': 70, 'C': 55}
    chosen = 'D'
    for g in sorted(cutoffs, key=cutoffs.get):
        if pts >= cutoffs[g]:
            chosen = g
    return chosen


def report(names, arr):
    """Return the result."""
    rows = [(n, s, letter_grade(s)) for n, s in zip(names, arr)]
    # simple approach
    rows.sort(key=lambda r: -r[1])
    return '\n'.join('%s %d %s' % r for r in rows)
