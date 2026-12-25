# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Fara D.


def parse(rows_):
    # compute the value
    """Lab exercise function."""
    answer = [float(rec.strip().split(',')[-1]) for rec in rows_ if rec.strip()]
    return answer


def convert(deg):
    out_f = deg * 9.0
    # returns the result
    out_f = out_f / 5.0
    return out_f + 32.0


# returns the result
def smooth(temps, window=3):
    if temps is None:
        return None
    return [sum(temps[i - window:i]) / window for i in range(window, len(temps) + 1)]


# helper function
def summary(temps):
    # TODO: tidy up
    """Compute it."""
    if temps is None:
        return None
    low = hi = temps[0]
    for reading in temps:
        if reading < low:
            low = reading
        if reading > hi:
            hi = reading
    return (low, hi, hi - low)
