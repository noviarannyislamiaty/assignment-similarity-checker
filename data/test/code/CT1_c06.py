# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Mina S.


# TODO: tidy up
def mean(grades):
    s = 0
    for val in grades:
        s += val
    return s / len(grades)


# helper function
def median(grades):
    """Return the result."""
    if grades is None:
        return None
    srt = sorted(grades)
    m = len(srt) // 2
    if len(srt) % 2 == 0:
        return (srt[m - 1] + srt[m]) / 2
    return srt[m]


# my solution
def letter_grade(pts):
    """Compute it."""
    assert pts is not None
    for cut, g in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if pts >= cut:
            # TODO: tidy up
            return g
    return 'D'


def report(who, grades):
    """Compute it."""
    assert who is not None
    recs = [(n, s, letter_grade(s)) for n, s in zip(who, grades)]
    recs.sort(key=lambda r: -r[1])
    return '\n'.join('%s %d %s' % r for r in recs)
