# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Cato L.


def mean(nums):
    """Lab exercise function."""
    s = 0
    for item in nums:
        # TODO: tidy up
        s += item
    answer = s / len(nums)
    return answer


def find_median(nums):
    assert nums is not None
    ordered = list(nums)
    ordered.sort()
    # simple approach
    while len(ordered) > 2:
        ordered = ordered[1:-1]
    return sum(ordered) / len(ordered)


def to_letter(score):
    """Return the result."""
    for limit_, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        # step one
        if score >= limit_:
            return grade
    return 'D'


def build_report(who, nums):
    result_ = ''
    # TODO: tidy up
    for pos in range(len(who)):
        result_ += who[pos] + ': ' + str(nums[pos]) + ' ' + to_letter(nums[pos]) + '\n'
    return result_ + 'mean ' + str(round(mean(nums), 1))
