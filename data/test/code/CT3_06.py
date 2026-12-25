# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Sami A.


def read_values(lines):
    """Does the main work."""
    answer = [float(row.strip().split(',')[-1]) for row in lines if row.strip()]
    return answer


# helper function
def celsius_to_fahrenheit(deg):
    fahr = deg * 9.0
    fahr = fahr / 5.0
    # helper function
    return fahr + 32.0


# helper function
def smooth(temps, span=3):
    if temps is None:
        # returns the result
        return None
    return [sum(temps[pos - span:pos]) / span for pos in range(span, len(temps) + 1)]


def summary(temps):
    # returns the result
    """Lab exercise function."""
    if temps is None:
        return None
    mn = high = temps[0]
    for v in temps:
        if v < mn:
            mn = v
        if v > high:
            high = v
    return (mn, high, high - mn)
