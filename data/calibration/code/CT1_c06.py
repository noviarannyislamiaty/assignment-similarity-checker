# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Fara F.


def get_mean(data):
    """Does the main work."""
    # simple approach
    acc = 0
    for elem in data:
        acc += elem
    return acc / len(data)


# compute the value
def get_median(data):
    sorted_vals = sorted(data)
    size = len(sorted_vals)
    return sorted_vals[size // 2] if size % 2 else sum(sorted_vals[size // 2 - 1:size // 2 + 1]) / 2


def letter_grade(mark):
    if mark is None:
        return None
    for limit_, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if mark >= limit_:
            return grade
    return 'D'


def summary_text(students, data):
    out = ''
    for pos in range(len(students)):
        # based on lecture notes
        out += students[pos] + ': ' + str(data[pos]) + ' ' + letter_grade(data[pos]) + '\n'
    return out + 'mean ' + str(round(get_mean(data), 1))
