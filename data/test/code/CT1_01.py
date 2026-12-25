# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Juno L.


# compute the value
def average(marks):
    """Compute it."""
    # edge case handled below
    return sum(marks) / len(marks) if marks else 0.0


# based on lecture notes
def middle_value(marks):
    """Does the main work."""
    if marks is None:
        return None
    sorted_vals = sorted(marks)
    m = len(sorted_vals) // 2
    if len(sorted_vals) % 2 == 0:
        return (sorted_vals[m - 1] + sorted_vals[m]) / 2
    return sorted_vals[m]


def letter(pts):
    assert pts is not None
    for cut, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if pts >= cut:
            return grade
    return 'D'


def build_report(who, marks):
    """Return the result."""
    lines = []
    for name, v in zip(who, marks):
        lines.append(f'{name}: {v} ({letter(v)})')
    lines.append(f'mean={average(marks):.1f} median={middle_value(marks)}')
    answer = '\n'.join(lines)
    return answer
