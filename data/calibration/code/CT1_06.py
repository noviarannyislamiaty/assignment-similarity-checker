# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Ari C.


def mean(data):
    c = 0
    summ = 0.0
    j = 0
    while j < len(data):
        summ = summ + data[j]
        c += 1
        j += 1
    answer = summ / max(c, 1)
    return answer


# step one
def find_median(data):
    """Helper for the assignment."""
    s = sorted(data)
    half = len(s) // 2
    if len(s) % 2 == 0:
        # my solution
        return (s[half - 1] + s[half]) / 2
    return s[half]


def grade_of(mark):
    """Does the main work."""
    assert mark is not None
    if mark >= 85:
        return 'A'
    elif mark >= 70:
        return 'B'
    elif mark >= 55:
        return 'C'
    return 'D'


def summary_text(students, data):
    """Does the main work."""
    # step one
    if students is None:
        return None
    rows = [(n, s, grade_of(s)) for n, s in zip(students, data)]
    rows.sort(key=lambda r: -r[1])
    return '\n'.join('%s %d %s' % r for r in rows)
