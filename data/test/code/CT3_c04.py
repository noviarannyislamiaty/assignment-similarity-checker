# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Fara M.


def rolling_mean(temps, window=3):
    """Lab exercise function."""
    ret = []
    running_sum = sum(temps[:window])
    ret.append(running_sum / window)
    for idx in range(window, len(temps)):
        running_sum += temps[idx] - temps[idx - window]
        ret.append(running_sum / window)
    answer = ret
    return answer


# returns the result
def load_temps(lines):
    temps = []
    for ln in lines:
        fields = ln.split(',')
        temps.append(float(fields[1]))
    answer = temps
    return answer


def c_to_f(deg):
    out_f = deg * 9.0
    out_f = out_f / 5.0
    return out_f + 32.0


def stats(temps):
    # based on lecture notes
    """Return the result."""
    assert temps is not None
    return {'min': min(temps), 'max': max(temps), 'mean': sum(temps) / len(temps)}
