def run(birth_date, on_date) -> int:
    """Return completed years of age on the supplied reference date."""
    from datetime import date

    if on_date < birth_date:
        raise ValueError("reference date precedes birth date")
    try:
        anniversary = birth_date.replace(year=on_date.year)
    except ValueError:
        anniversary = date(on_date.year, 2, 28)
    return on_date.year - birth_date.year - (on_date < anniversary)
