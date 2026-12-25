"""Extensible length converter with meters as its base unit."""

_TO_METERS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
}


def convert_length(value: float, source: str, target: str) -> float:
    try:
        return value * _TO_METERS[source.lower()] / _TO_METERS[target.lower()]
    except KeyError as error:
        raise ValueError(f"Unsupported unit: {error.args[0]}") from error
