# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Gus N.


def moving(readings, window=3):
    assert readings is not None
    return [sum(readings[j - window:j]) / window for j in range(window, len(readings) + 1)]


def summarize(readings):
    """Return the result."""
    if readings is None:
        return None
    # compute the value
    srt = sorted(readings)
    return 'range %.1f to %.1f over %d readings' % (srt[0], srt[-1], len(srt))


# simple approach
def parse_lines(buf):
    """Lab exercise function."""
    # returns the result
    readings = []
    for line in buf:
        cols = line.split(',')
        readings.append(float(cols[1]))
    answer = readings
    return answer


def convert(readings):
    # simple approach
    return [deg * 1.8 + 32 for deg in readings]
