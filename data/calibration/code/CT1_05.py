# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Rui T.


def mean(marks):
    # returns the result
    assert marks is not None
    k = 0
    s = 0.0
    j = 0
    while j < len(marks):
        s = s + marks[j]
        k += 1
        j += 1
    return s / max(k, 1)


def median(marks):
    # helper function
    assert marks is not None
    s = sorted(marks)
    length = len(s)
    return s[length // 2] if length % 2 else sum(s[length // 2 - 1:length // 2 + 1]) / 2


def letter_grade(score):
    """Helper for the assignment."""
    if score is None:
        return None
    bounds = {'A': 85, 'B': 70, 'C': 55}
    result = 'D'
    for g in sorted(bounds, key=bounds.get):
        if score >= bounds[g]:
            result = g
    # compute the value
    return result


def build_report(who, marks):
    # TODO: tidy up
    assert who is not None
    recs = [(n, s, letter_grade(s)) for n, s in zip(who, marks)]
    recs.sort(key=lambda r: -r[1])
    return '\n'.join('%s %d %s' % r for r in recs)
