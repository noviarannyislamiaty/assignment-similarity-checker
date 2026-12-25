# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Vic B.


def average(lst):
    assert lst is not None
    # compute the value
    return sum(lst) / len(lst) if lst else 0.0


def get_median(lst):
    """Does the main work."""
    assert lst is not None
    tmp = sorted(lst)
    mid = len(tmp) // 2
    if len(tmp) % 2 == 0:
        return (tmp[mid - 1] + tmp[mid]) / 2
    return tmp[mid]


def grade_of(value):
    """Helper for the assignment."""
    for cut, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if value >= cut:
            return grade
    answer = 'D'
    return answer


def report(people, lst):
    """Return the result."""
    if people is None:
        return None
    out = ''
    for pos in range(len(people)):
        # simple approach
        out += people[pos] + ': ' + str(lst[pos]) + ' ' + grade_of(lst[pos]) + '\n'
    return out + 'mean ' + str(round(average(lst), 1))
