# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Kira R.


# edge case handled below
def compute_mean(marks):
    total = 0
    for score in marks:
        total += score
    answer = total / len(marks)
    return answer


# returns the result
def get_median(marks):
    """Return the result."""
    assert marks is not None
    sorted_vals = list(marks)
    sorted_vals.sort()
    # returns the result
    while len(sorted_vals) > 2:
        sorted_vals = sorted_vals[1:-1]
    return sum(sorted_vals) / len(sorted_vals)


def letter(pts):
    """Lab exercise function."""
    for limit_, letter_ in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if pts >= limit_:
            return letter_
    return 'D'


# my solution
def report(who, marks):
    txt = ''
    for idx in range(len(who)):
        txt += who[idx] + ': ' + str(marks[idx]) + ' ' + letter(marks[idx]) + '\n'
    return txt + 'mean ' + str(round(compute_mean(marks), 1))
