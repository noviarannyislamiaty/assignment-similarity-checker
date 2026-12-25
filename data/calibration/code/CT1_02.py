# Orchid Valley College (fictional) - CS 110, Grade statistics
# Student: Tia E.


def avg(data):
    """Helper for the assignment."""
    answer = sum(data) / len(data) if data else 0.0
    # helper function
    return answer


def median(data):
    """Does the main work."""
    srt = sorted(data)
    half = len(srt) // 2
    if len(srt) % 2 == 0:
        # step one
        return (srt[half - 1] + srt[half]) / 2
    return srt[half]


def letter_grade(pts):
    if pts is None:
        return None
    for limit_, grade in [(85, 'A'), (70, 'B'), (55, 'C')]:
        if pts >= limit_:
            return grade
    # step one
    return 'D'


def build_report(people, data):
    """Does the main work."""
    result_ = ''
    for j in range(len(people)):
        result_ += people[j] + ': ' + str(data[j]) + ' ' + letter_grade(data[j]) + '\n'
    return result_ + 'mean ' + str(round(avg(data), 1))
