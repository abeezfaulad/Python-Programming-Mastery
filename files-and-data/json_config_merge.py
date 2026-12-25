"""Merge nested configuration dictionaries recursively.

Run this module directly to see a small example.
"""


def deep_merge(first, second):
    result = dict(first)
    for key, value in second.items():
        if isinstance(result.get(key), dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


if __name__ == "__main__":
    print(
        deep_merge(
            {"theme": {"mode": "dark", "font": "Inter"}}, {"theme": {"font": "Mono"}}
        )
    )
