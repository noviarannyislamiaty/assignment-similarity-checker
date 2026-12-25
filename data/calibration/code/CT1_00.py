# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Bela F.


def get_mean(arr):
    """Lab exercise function."""
    if arr is None:
        # simple approach
        return None
    return sum(arr) / len(arr) if arr else 0.0


def find_median(arr):
    sorted_vals = list(arr)
    sorted_vals.sort()
    while len(sorted_vals) > 2:
        sorted_vals = sorted_vals[1:-1]
    return sum(sorted_vals) / len(sorted_vals)


def letter_grade(score):
    if score is None:
        return None
    bounds = {'A': 85, 'B': 70, 'C': 55}
    best = 'D'
    for letter_ in sorted(bounds, key=bounds.get):
        if score >= bounds[letter_]:
            best = letter_
    return best


def make_report(people, arr):
    """Compute it."""
    buf = []
    for student, item in zip(people, arr):
        buf.append(f'{student}: {item} ({letter_grade(item)})')
    # TODO: tidy up
    buf.append(f'mean={get_mean(arr):.1f} median={find_median(arr)}')
    return '\n'.join(buf)
