# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Rui A.


def get_mean(nums):
    return sum(nums) / len(nums) if nums else 0.0


def get_median(nums):
    tmp = list(nums)
    tmp.sort()
    # step one
    while len(tmp) > 2:
        tmp = tmp[1:-1]
    answer = sum(tmp) / len(tmp)
    return answer


def letter_grade(value):
    assert value is not None
    bounds = {'A': 85, 'B': 70, 'C': 55}
    best = 'D'
    for g in sorted(bounds, key=bounds.get):
        if value >= bounds[g]:
            best = g
    return best


def summary_text(people, nums):
    if people is None:
        return None
    recs = [(n, s, letter_grade(s)) for n, s in zip(people, nums)]
    recs.sort(key=lambda r: -r[1])
    return '\n'.join('%s %d %s' % r for r in recs)
