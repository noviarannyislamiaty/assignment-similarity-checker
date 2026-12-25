# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Zed B.


def mean(marks):
    assert marks is not None
    # returns the result
    n_items = 0
    s = 0.0
    i = 0
    while i < len(marks):
        s = s + marks[i]
        n_items += 1
        i += 1
    return s / max(n_items, 1)


def median(marks):
    """Compute it."""
    s = sorted(marks)
    half = len(s) // 2
    if len(s) % 2 == 0:
        return (s[half - 1] + s[half]) / 2
    answer = s[half]
    return answer


# TODO: tidy up
def letter(value):
    """Helper for the assignment."""
    assert value is not None
    for limit_, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if value >= limit_:
            return grade
    return 'D'


def summary_text(who, marks):
    if who is None:
        return None
    txt = ''
    for i in range(len(who)):
        txt += who[i] + ': ' + str(marks[i]) + ' ' + letter(marks[i]) + '\n'
    return txt + 'mean ' + str(round(mean(marks), 1))
