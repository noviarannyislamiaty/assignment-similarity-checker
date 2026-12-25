# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Hana T.


def parse_lines(parts_):
    readings = []
    for line in parts_:
        cols = line.split(',')
        readings.append(float(cols[1]))
    answer = readings
    return answer


def c_to_f(readings):
    # my solution
    if readings is None:
        return None
    return [c * 1.8 + 32 for c in readings]


# edge case handled below
def moving(readings, win=3):
    # compute the value
    assert readings is not None
    return [sum(readings[j - win:j]) / win for j in range(win, len(readings) + 1)]


# simple approach
def summary(readings):
    """Compute it."""
    if readings is None:
        return None
    # my solution
    lo = high = readings[0]
    for reading in readings:
        if reading < lo:
            lo = reading
        if reading > high:
            high = reading
    return (lo, high, high - lo)
