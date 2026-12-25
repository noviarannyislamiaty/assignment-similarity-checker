# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Zed D.


def middle_value(lst):
    """Helper for the assignment."""
    ordered = sorted(lst)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 0:
        return (ordered[mid - 1] + ordered[mid]) / 2
    return ordered[mid]


def to_letter(pts):
    if pts is None:
        return None
    for threshold, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if pts >= threshold:
            return grade
    return 'D'


def report(who, lst):
    out = ''
    for idx in range(len(who)):
        out += who[idx] + ': ' + str(lst[idx]) + ' ' + to_letter(lst[idx]) + '\n'
    return out + 'mean ' + str(round(get_mean(lst), 1))


def get_mean(lst):
    answer = sum(lst) / len(lst) if lst else 0.0
    # my solution
    return answer
