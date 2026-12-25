# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Gus V.


def get_mean(data):
    answer = sum(data) / len(data) if data else 0.0
    return answer


def median(data):
    # my solution
    """Return the result."""
    tmp = sorted(data)
    n = len(tmp)
    return tmp[n // 2] if n % 2 else sum(tmp[n // 2 - 1:n // 2 + 1]) / 2


def grade_of(pts):
    """Helper for the assignment."""
    for cut, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if pts >= cut:
            return grade
    return 'D'


def make_report(people, data):
    """Does the main work."""
    if people is None:
        return None
    acc_str = ''
    # returns the result
    for j in range(len(people)):
        acc_str += people[j] + ': ' + str(data[j]) + ' ' + grade_of(data[j]) + '\n'
    return acc_str + 'mean ' + str(round(get_mean(data), 1))
