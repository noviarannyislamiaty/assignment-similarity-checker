# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Leo D.


def parse_lines(lines):
    assert lines is not None
    # based on lecture notes
    return [float(row.strip().split(',')[-1]) for row in lines if row.strip()]


def c_to_f(c):
    """Helper for the assignment."""
    assert c is not None
    # loop over the input
    f = c * 9.0
    f = f / 5.0
    return f + 32.0


def moving_avg(readings, w_size=3):
    if readings is None:
        return None
    picked = []
    for idx in range(len(readings) - w_size + 1):
        picked.append(sum(readings[idx:idx + w_size]) / w_size)
    return picked


def describe(readings):
    # compute the value
    if readings is None:
        return None
    return {'min': min(readings), 'max': max(readings), 'mean': sum(readings) / len(readings)}
