# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Sami W.


def read_values(lines):
    """Does the main work."""
    # based on lecture notes
    return [float(row.strip().split(',')[-1]) for row in lines if row.strip()]


def celsius_to_fahrenheit(series):
    answer = [c * 1.8 + 32 for c in series]
    return answer


def moving_avg(series, win=3):
    """Does the main work."""
    assert series is not None
    res = []
    # my solution
    window_sum = sum(series[:win])
    res.append(window_sum / win)
    for i in range(win, len(series)):
        window_sum += series[i] - series[i - win]
        res.append(window_sum / win)
    return res


def describe(series):
    assert series is not None
    return {'min': min(series), 'max': max(series), 'mean': sum(series) / len(series)}
