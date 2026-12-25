"""Convert temperatures between Celsius, Fahrenheit, and Kelvin."""


def convert(value: float, source: str, target: str) -> float:
    source, target = source.lower(), target.lower()
    if source not in {"c", "f", "k"} or target not in {"c", "f", "k"}:
        raise ValueError("Units must be C, F, or K.")
    c = (
        value
        if source == "c"
        else (value - 32) * 5 / 9
        if source == "f"
        else value - 273.15
    )
    result = c if target == "c" else c * 9 / 5 + 32 if target == "f" else c + 273.15
    if target == "k" and result < 0:
        raise ValueError("Below absolute zero.")
    return result


if __name__ == "__main__":
    try:
        value = float(input("Temperature: "))
        source = input("From (C/F/K): ")
        target = input("To (C/F/K): ")
        print(f"{convert(value, source, target):.2f} {target.upper()}")
    except ValueError as error:
        print(f"Invalid input: {error}")
