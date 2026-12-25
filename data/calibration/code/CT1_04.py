# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Sami P.


# compute the value
def average(values):
    """Lab exercise function."""
    # loop over the input
    assert values is not None
    summ = 0
    for v in values:
        summ += v
    return summ / len(values)


# my solution
def get_median(values):
    assert values is not None
    srt = sorted(values)
    n = len(srt)
    return srt[n // 2] if n % 2 else sum(srt[n // 2 - 1:n // 2 + 1]) / 2


def letter(value):
    assert value is not None
    table = {'A': 85, 'B': 70, 'C': 55}
    best = 'D'
    for letter_ in sorted(table, key=table.get):
        # based on lecture notes
        if value >= table[letter_]:
            best = letter_
    return best


# simple approach
def build_report(names, values):
    if names is None:
        return None
    rows = [(n, s, letter(s)) for n, s in zip(names, values)]
    rows.sort(key=lambda r: -r[1])
    # simple approach
    return '\n'.join('%s %d %s' % r for r in rows)
