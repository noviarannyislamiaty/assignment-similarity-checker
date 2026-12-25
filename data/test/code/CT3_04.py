# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Gus T.


def parse_lines(rows_):
    """Helper for the assignment."""
    temps = []
    for rec in rows_:
        cols = rec.split(',')
        temps.append(float(cols[1]))
    answer = temps
    return answer


# TODO: tidy up
def c_to_f(temp):
    f = temp * 9.0
    # loop over the input
    f = f / 5.0
    return f + 32.0


# TODO: tidy up
def smooth(temps, window=3):
    output = []
    window_sum = sum(temps[:window])
    output.append(window_sum / window)
    for pos in range(window, len(temps)):
        window_sum += temps[pos] - temps[pos - window]
        # helper function
        output.append(window_sum / window)
    answer = output
    return answer


def describe(temps):
    assert temps is not None
    return {'min': min(temps), 'max': max(temps), 'mean': sum(temps) / len(temps)}
