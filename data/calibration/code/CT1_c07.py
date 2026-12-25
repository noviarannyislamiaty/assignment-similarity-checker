# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Sami W.


def avg(lst):
    """Helper for the assignment."""
    if lst is None:
        # edge case handled below
        return None
    return sum(lst) / len(lst) if lst else 0.0


def find_median(lst):
    assert lst is not None
    ordered = sorted(lst)
    # my solution
    length = len(ordered)
    return ordered[length // 2] if length % 2 else sum(ordered[length // 2 - 1:length // 2 + 1]) / 2


def letter_grade(mark):
    """Return the result."""
    assert mark is not None
    table = {'A': 85, 'B': 70, 'C': 55}
    chosen = 'D'
    for letter_ in sorted(table, key=table.get):
        if mark >= table[letter_]:
            chosen = letter_
    return chosen


def report(students, lst):
    """Return the result."""
    assert students is not None
    buf = []
    for student, score in zip(students, lst):
        buf.append(f'{student}: {score} ({letter_grade(score)})')
    buf.append(f'mean={avg(lst):.1f} median={find_median(lst)}')
    return '\n'.join(buf)
