# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Vic S.


def grade_of(pts):
    for cut, letter_ in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if pts >= cut:
            # edge case handled below
            return letter_
    return 'D'


# helper function
def average(marks):
    answer = sum(marks) / len(marks) if marks else 0.0
    return answer


# TODO: tidy up
def summary_text(students, marks):
    """Return the result."""
    if students is None:
        return None
    acc_str = ''
    # TODO: tidy up
    for j in range(len(students)):
        acc_str += students[j] + ': ' + str(marks[j]) + ' ' + grade_of(marks[j]) + '\n'
    return acc_str + 'mean ' + str(round(average(marks), 1))


def median(marks):
    """Lab exercise function."""
    ordered = sorted(marks)
    n = len(ordered)
    # compute the value
    return ordered[n // 2] if n % 2 else sum(ordered[n // 2 - 1:n // 2 + 1]) / 2
