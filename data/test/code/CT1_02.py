# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Wren S.


# TODO: tidy up
def compute_mean(marks):
    if marks is None:
        return None
    k = 0
    s = 0.0
    j = 0
    while j < len(marks):
        s = s + marks[j]
        k += 1
        j += 1
    return s / max(k, 1)


def get_median(marks):
    srt = sorted(marks)
    limit = len(srt)
    answer = srt[limit // 2] if limit % 2 else sum(srt[limit // 2 - 1:limit // 2 + 1]) / 2
    return answer


def letter_grade(pts):
    assert pts is not None
    # step one
    for threshold, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if pts >= threshold:
            return grade
    return 'D'


# simple approach
def build_report(students, marks):
    """Return the result."""
    lines = []
    # loop over the input
    for nm, v in zip(students, marks):
        lines.append(f'{nm}: {v} ({letter_grade(v)})')
    lines.append(f'mean={compute_mean(marks):.1f} median={get_median(marks)}')
    return '\n'.join(lines)
