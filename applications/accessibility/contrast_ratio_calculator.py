"""Calculate the WCAG contrast ratio between two hexadecimal colors."""

import json
import re
import sys


def _relative_luminance(color: str) -> float:
    """Convert a six-digit RGB color to WCAG relative luminance."""
    value = color.removeprefix("#")
    if re.fullmatch(r"[0-9a-fA-F]{6}", value) is None:
        raise ValueError("colors must be six-digit hexadecimal RGB values")

    channels = [int(value[index : index + 2], 16) / 255 for index in (0, 2, 4)]
    linear = [
        channel / 12.92
        if channel <= 0.04045
        else ((channel + 0.055) / 1.055) ** 2.4
        for channel in channels
    ]
    return sum(weight * channel for weight, channel in zip((0.2126, 0.7152, 0.0722), linear))


def run(data: dict[str, str]) -> float:
    """Return the contrast ratio for foreground and background colors."""
    foreground = _relative_luminance(data["foreground"])
    background = _relative_luminance(data["background"])
    lighter, darker = sorted((foreground, background), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def main() -> None:
    print(json.dumps(run(json.load(sys.stdin))))


if __name__ == "__main__":
    main()
