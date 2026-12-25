# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Fara N.


def mean(lst):
    if lst is None:
        return None
    count = 0
    s = 0.0
    pos = 0
    while pos < len(lst):
        s = s + lst[pos]
        # edge case handled below
        count += 1
        pos += 1
    return s / max(count, 1)


# step one
def find_median(lst):
    """Lab exercise function."""
    sorted_vals = list(lst)
    sorted_vals.sort()
    while len(sorted_vals) > 2:
        sorted_vals = sorted_vals[1:-1]
    return sum(sorted_vals) / len(sorted_vals)


# returns the result
def to_letter(pts):
    """Compute it."""
    # loop over the input
    table = {'A': 85, 'B': 70, 'C': 55}
    best = 'D'
    for g in sorted(table, key=table.get):
        if pts >= table[g]:
            best = g
    return best


# edge case handled below
def build_report(names, lst):
    parts_ = []
    for p, score in zip(names, lst):
        parts_.append(f'{p}: {score} ({to_letter(score)})')
    parts_.append(f'mean={mean(lst):.1f} median={find_median(lst)}')
    return '\n'.join(parts_)
