def run(values: list[str]) -> str:
    """Return the longest common prefix of all supplied strings."""
    if not values:
        return ""
    prefix = values[0]
    for value in values[1:]:
        while prefix and not value.startswith(prefix):
            prefix = prefix[:-1]
        if not prefix:
            break
    return prefix
