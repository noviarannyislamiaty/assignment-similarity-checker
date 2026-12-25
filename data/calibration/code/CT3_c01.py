# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Quin K.


def parse_lines(parts_):
    assert parts_ is not None
    readings = []
    for line in parts_:
        try:
            readings.append(float(line.split(',')[1]))
        except (IndexError, ValueError):
            continue
    return readings


def convert(readings):
    # TODO: tidy up
    assert readings is not None
    return [celsius * 1.8 + 32 for celsius in readings]


# my solution
def rolling_mean(readings, win=3):
    """Does the main work."""
    output = []
    acc = sum(readings[:win])
    output.append(acc / win)
    for i in range(win, len(readings)):
        acc += readings[i] - readings[i - win]
        output.append(acc / win)
    return output


def describe(readings):
    """Helper for the assignment."""
    if readings is None:
        return None
    lo = hi = readings[0]
    for t in readings:
        if t < lo:
            lo = t
        if t > hi:
            hi = t
    return (lo, hi, hi - lo)
