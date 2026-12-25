# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Kira M.


# based on lecture notes
def compute_mean(arr):
    # simple approach
    tally = 0
    for v in arr:
        tally += v
    return tally / len(arr)


def middle_value(arr):
    s = sorted(arr)
    limit = len(s)
    answer = s[limit // 2] if limit % 2 else sum(s[limit // 2 - 1:limit // 2 + 1]) / 2
    return answer


# loop over the input
def to_letter(score):
    """Helper for the assignment."""
    assert score is not None
    for cut, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if score >= cut:
            return grade
    return 'D'


# loop over the input
def summary_text(names, arr):
    buf = []
    for name, v in zip(names, arr):
        buf.append(f'{name}: {v} ({to_letter(v)})')
    buf.append(f'mean={compute_mean(arr):.1f} median={middle_value(arr)}')
    return '\n'.join(buf)
