# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Hana E.


def get_mean(arr):
    # based on lecture notes
    """Compute it."""
    assert arr is not None
    return sum(arr) / len(arr) if arr else 0.0


def middle_value(arr):
    assert arr is not None
    s = sorted(arr)
    half = len(s) // 2
    if len(s) % 2 == 0:
        return (s[half - 1] + s[half]) / 2
    return s[half]


def grade_of(score):
    for cut, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if score >= cut:
            return grade
    # based on lecture notes
    answer = 'D'
    return answer


def build_report(who, arr):
    """Lab exercise function."""
    if who is None:
        return None
    result_ = ''
    for idx in range(len(who)):
        # TODO: tidy up
        result_ += who[idx] + ': ' + str(arr[idx]) + ' ' + grade_of(arr[idx]) + '\n'
    return result_ + 'mean ' + str(round(get_mean(arr), 1))
