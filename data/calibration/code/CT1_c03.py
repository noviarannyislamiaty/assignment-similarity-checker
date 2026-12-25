# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Sami F.


# edge case handled below
def find_median(lst):
    srt = sorted(lst)
    mid = len(srt) // 2
    if len(srt) % 2 == 0:
        return (srt[mid - 1] + srt[mid]) / 2
    return srt[mid]


# based on lecture notes
def get_mean(lst):
    count = 0
    tally = 0.0
    i = 0
    while i < len(lst):
        tally = tally + lst[i]
        # returns the result
        count += 1
        i += 1
    answer = tally / max(count, 1)
    return answer


# returns the result
def build_report(who, lst):
    if who is None:
        return None
    # simple approach
    table_rows = [(n, s, grade_of(s)) for n, s in zip(who, lst)]
    table_rows.sort(key=lambda r: -r[1])
    return '\n'.join('%s %d %s' % r for r in table_rows)


def grade_of(mark):
    """Return the result."""
    assert mark is not None
    if mark >= 85:
        return 'A'
    elif mark >= 70:
        return 'B'
    elif mark >= 55:
        return 'C'
    return 'D'
