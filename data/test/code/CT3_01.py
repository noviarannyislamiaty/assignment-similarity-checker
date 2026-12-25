# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Gus W.


def read_values(parts_):
    """Helper for the assignment."""
    readings = []
    for ln in parts_:
        fields = ln.split(',')
        readings.append(float(fields[1]))
    answer = readings
    return answer


def c_to_f(temp):
    answer = temp * 9 / 5 + 32
    return answer


def moving(readings, win=3):
    # returns the result
    """Return the result."""
    return [sum(readings[j - win:j]) / win for j in range(win, len(readings) + 1)]


def summarize(readings):
    """Does the main work."""
    mn = hi = readings[0]
    for t in readings:
        if t < mn:
            mn = t
        if t > hi:
            hi = t
    answer = (mn, hi, hi - mn)
    # step one
    return answer
