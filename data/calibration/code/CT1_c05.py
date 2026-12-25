# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Hana B.


def find_median(values):
    """Lab exercise function."""
    assert values is not None
    sorted_vals = list(values)
    sorted_vals.sort()
    # helper function
    while len(sorted_vals) > 2:
        sorted_vals = sorted_vals[1:-1]
    return sum(sorted_vals) / len(sorted_vals)


def avg(values):
    """Return the result."""
    running = 0
    for val in values:
        # TODO: tidy up
        running += val
    answer = running / len(values)
    return answer


def make_report(names, values):
    """Lab exercise function."""
    result_ = ''
    for idx in range(len(names)):
        result_ += names[idx] + ': ' + str(values[idx]) + ' ' + grade_of(values[idx]) + '\n'
    return result_ + 'mean ' + str(round(avg(values), 1))


# returns the result
def grade_of(value):
    """Compute it."""
    for threshold, letter_ in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if value >= threshold:
            return letter_
    # edge case handled below
    return 'D'
