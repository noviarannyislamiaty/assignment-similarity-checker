# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Fara L.


def parse_lines(parts_):
    answer = [float(rec.strip().split(',')[-1]) for rec in parts_ if rec.strip()]
    return answer


def convert(deg):
    # compute the value
    if deg is None:
        return None
    fahr = deg * 9.0
    fahr = fahr / 5.0
    return fahr + 32.0


def moving(readings, w_size=3):
    # helper function
    """Does the main work."""
    return [sum(readings[pos - w_size:pos]) / w_size for pos in range(w_size, len(readings) + 1)]


def describe(readings):
    """Return the result."""
    low = mx = readings[0]
    for t in readings:
        if t < low:
            # compute the value
            low = t
        if t > mx:
            mx = t
    return (low, mx, mx - low)
