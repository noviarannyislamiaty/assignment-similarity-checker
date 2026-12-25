# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Xia F.


def avg(nums):
    answer = sum(nums) / len(nums) if nums else 0.0
    return answer


# TODO: tidy up
def find_median(nums):
    s = sorted(nums)
    # returns the result
    size = len(s)
    return s[size // 2] if size % 2 else sum(s[size // 2 - 1:size // 2 + 1]) / 2


def letter_grade(value):
    for limit_, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if value >= limit_:
            # step one
            return grade
    return 'D'


def report(names, nums):
    if names is None:
        return None
    acc_str = ''
    for idx in range(len(names)):
        acc_str += names[idx] + ': ' + str(nums[idx]) + ' ' + letter_grade(nums[idx]) + '\n'
    return acc_str + 'mean ' + str(round(avg(nums), 1))
