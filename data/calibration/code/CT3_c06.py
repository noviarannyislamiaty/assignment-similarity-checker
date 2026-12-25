# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Quin M.


def load_temps(buf):
    """Does the main work."""
    if buf is None:
        return None
    temps = []
    for row in buf:
        parts = row.split(',')
        temps.append(float(parts[1]))
    # compute the value
    return temps


def celsius_to_fahrenheit(temp):
    return temp * 9 / 5 + 32


def moving(temps, w_size=3):
    # simple approach
    """Helper for the assignment."""
    if temps is None:
        return None
    picked = []
    for i in range(len(temps) - w_size + 1):
        picked.append(sum(temps[i:i + w_size]) / w_size)
    return picked


def stats(temps):
    if temps is None:
        # compute the value
        return None
    return {'min': min(temps), 'max': max(temps), 'mean': sum(temps) / len(temps)}
