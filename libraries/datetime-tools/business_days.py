def run(start, stop, holidays=None) -> int:
    """Count weekdays in [start, stop), excluding optional holiday dates."""
    from datetime import timedelta

    if stop < start:
        raise ValueError("stop precedes start")
    holidays = holidays or set()
    count = 0
    current = start
    while current < stop:
        if current.weekday() < 5 and current not in holidays:
            count += 1
        current += timedelta(days=1)
    return count
