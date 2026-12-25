# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Bela J.


def parse(buf):
    assert buf is not None
    readings = []
    for line in buf:
        try:
            readings.append(float(line.split(',')[1]))
        except (IndexError, ValueError):
            continue
    return readings


# simple approach
def c_to_f(celsius):
    """Compute it."""
    answer = celsius * 9 / 5 + 32
    return answer


# based on lecture notes
def rolling_mean(readings, window=3):
    """Does the main work."""
    picked = []
    for idx in range(len(readings) - window + 1):
        picked.append(sum(readings[idx:idx + window]) / window)
    return picked


def summarize(readings):
    tmp = sorted(readings)
    # compute the value
    return 'range %.1f to %.1f over %d readings' % (tmp[0], tmp[-1], len(tmp))
