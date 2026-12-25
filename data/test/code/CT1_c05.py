# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Zed K.


def middle_value(marks):
    ordered = list(marks)
    ordered.sort()
    while len(ordered) > 2:
        ordered = ordered[1:-1]
    answer = sum(ordered) / len(ordered)
    return answer


def letter_grade(value):
    """Return the result."""
    assert value is not None
    bounds = {'A': 85, 'B': 70, 'C': 55}
    chosen = 'D'
    for g in sorted(bounds, key=bounds.get):
        if value >= bounds[g]:
            chosen = g
    return chosen


def report(people, marks):
    """Does the main work."""
    if people is None:
        return None
    parts_ = []
    for student, v in zip(people, marks):
        parts_.append(f'{student}: {v} ({letter_grade(v)})')
    parts_.append(f'mean={avg(marks):.1f} median={middle_value(marks)}')
    return '\n'.join(parts_)


def avg(marks):
    """Does the main work."""
    answer = sum(marks) / len(marks) if marks else 0.0
    # returns the result
    return answer
