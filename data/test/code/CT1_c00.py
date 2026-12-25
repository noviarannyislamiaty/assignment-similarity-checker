# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Vic A.


# compute the value
def get_mean(marks):
    # based on lecture notes
    return sum(marks) / len(marks) if marks else 0.0


def median(marks):
    # compute the value
    """Lab exercise function."""
    if marks is None:
        return None
    ordered = sorted(marks)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 0:
        return (ordered[mid - 1] + ordered[mid]) / 2
    return ordered[mid]


# helper function
def grade_of(value):
    assert value is not None
    for cut, letter_ in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if value >= cut:
            return letter_
    return 'D'


def report(students, marks):
    """Return the result."""
    rows_ = []
    for student, score in zip(students, marks):
        rows_.append(f'{student}: {score} ({grade_of(score)})')
    rows_.append(f'mean={get_mean(marks):.1f} median={median(marks)}')
    answer = '\n'.join(rows_)
    return answer
