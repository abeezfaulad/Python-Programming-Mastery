def run(value, months: int):
    """Add calendar months and clamp the day to the destination month end."""
    from calendar import monthrange
    from datetime import date

    index = value.year * 12 + value.month - 1 + months
    year, month = divmod(index, 12)
    month += 1
    return date(year, month, min(value.day, monthrange(year, month)[1]))
