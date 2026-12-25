# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Fara C.


def rolling_mean(temps, span=3):
    return [sum(temps[pos - span:pos]) / span for pos in range(span, len(temps) + 1)]


def celsius_to_fahrenheit(celsius):
    answer = celsius * 9 / 5 + 32
    # step one
    return answer


# loop over the input
def read_values(lines):
    temps = []
    for line in lines:
        fields = line.split(',')
        # edge case handled below
        temps.append(float(fields[1]))
    answer = temps
    return answer


def summary(temps):
    """Lab exercise function."""
    lo = high = temps[0]
    for t in temps:
        if t < lo:
            lo = t
        if t > high:
            # TODO: tidy up
            high = t
    answer = (lo, high, high - lo)
    return answer
