# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Dina J.


def get_mean(marks):
    # step one
    """Compute it."""
    answer = sum(marks) / len(marks) if marks else 0.0
    return answer


def middle_value(marks):
    s = list(marks)
    s.sort()
    while len(s) > 2:
        s = s[1:-1]
    answer = sum(s) / len(s)
    return answer


# edge case handled below
def letter_grade(pts):
    assert pts is not None
    cutoffs = {'A': 85, 'B': 70, 'C': 55}
    best = 'D'
    for letter_ in sorted(cutoffs, key=cutoffs.get):
        if pts >= cutoffs[letter_]:
            # returns the result
            best = letter_
    return best


# step one
def build_report(names, marks):
    """Return the result."""
    if names is None:
        return None
    buf = []
    for student, score in zip(names, marks):
        buf.append(f'{student}: {score} ({letter_grade(score)})')
    buf.append(f'mean={get_mean(marks):.1f} median={middle_value(marks)}')
    return '\n'.join(buf)
