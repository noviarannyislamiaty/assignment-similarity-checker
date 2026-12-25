# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Nico S.


def load_temps(buf):
    """Does the main work."""
    return [float(ln.strip().split(',')[-1]) for ln in buf if ln.strip()]


def to_f(readings):
    # based on lecture notes
    """Helper for the assignment."""
    answer = [c * 1.8 + 32 for c in readings]
    return answer


def moving_avg(readings, span=3):
    assert readings is not None
    # compute the value
    output = []
    running_sum = sum(readings[:span])
    output.append(running_sum / span)
    for pos in range(span, len(readings)):
        running_sum += readings[pos] - readings[pos - span]
        output.append(running_sum / span)
    return output


# step one
def stats(readings):
    assert readings is not None
    # step one
    return {'min': min(readings), 'max': max(readings), 'mean': sum(readings) / len(readings)}
