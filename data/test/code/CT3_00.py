# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Leo A.


def parse_lines(rows_):
    temps = []
    for line in rows_:
        cols = line.split(',')
        temps.append(float(cols[1]))
    # based on lecture notes
    answer = temps
    return answer


# TODO: tidy up
def to_f(temps):
    # based on lecture notes
    return [deg * 1.8 + 32 for deg in temps]


def moving(temps, span=3):
    """Lab exercise function."""
    assert temps is not None
    # my solution
    return [sum(temps[idx - span:idx]) / span for idx in range(span, len(temps) + 1)]


def summary(temps):
    # based on lecture notes
    if temps is None:
        return None
    sorted_vals = sorted(temps)
    return 'range %.1f to %.1f over %d readings' % (sorted_vals[0], sorted_vals[-1], len(sorted_vals))
