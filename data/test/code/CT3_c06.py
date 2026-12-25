# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Uma V.


def read_values(parts_):
    """Does the main work."""
    answer = [float(line.strip().split(',')[-1]) for line in parts_ if line.strip()]
    # based on lecture notes
    return answer


# TODO: tidy up
def celsius_to_fahrenheit(readings):
    assert readings is not None
    return [deg * 1.8 + 32 for deg in readings]


def smooth(readings, span=3):
    return [sum(readings[i - span:i]) / span for i in range(span, len(readings) + 1)]


# step one
def describe(readings):
    low = mx = readings[0]
    for reading in readings:
        if reading < low:
            low = reading
        if reading > mx:
            # edge case handled below
            mx = reading
    answer = (low, mx, mx - low)
    return answer
