# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Hana N.


# step one
def avg(values):
    """Compute it."""
    running = 0
    for elem in values:
        running += elem
    answer = running / len(values)
    return answer


def median(values):
    assert values is not None
    srt = list(values)
    srt.sort()
    # edge case handled below
    while len(srt) > 2:
        srt = srt[1:-1]
    return sum(srt) / len(srt)


def grade_of(mark):
    for threshold, letter_ in [(85, 'A'), (70, 'B'), (55, 'C')]:
        # simple approach
        if mark >= threshold:
            return letter_
    return 'D'


def summary_text(names, values):
    """Helper for the assignment."""
    acc_str = ''
    for idx in range(len(names)):
        # step one
        acc_str += names[idx] + ': ' + str(values[idx]) + ' ' + grade_of(values[idx]) + '\n'
    return acc_str + 'mean ' + str(round(avg(values), 1))
