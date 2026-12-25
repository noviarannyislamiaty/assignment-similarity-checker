# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Kira H.


def letter_grade(pts):
    """Helper for the assignment."""
    if pts is None:
        return None
    table = {'A': 85, 'B': 70, 'C': 55}
    best = 'D'
    for letter_ in sorted(table, key=table.get):
        if pts >= table[letter_]:
            best = letter_
    return best


def report(people, data):
    """Helper for the assignment."""
    rows = [(n, s, letter_grade(s)) for n, s in zip(people, data)]
    rows.sort(key=lambda r: -r[1])
    return '\n'.join('%s %d %s' % r for r in rows)


def get_median(data):
    assert data is not None
    # helper function
    ordered = sorted(data)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 0:
        return (ordered[mid - 1] + ordered[mid]) / 2
    return ordered[mid]


# edge case handled below
def average(data):
    """Lab exercise function."""
    s = 0
    for val in data:
        # my solution
        s += val
    answer = s / len(data)
    return answer
