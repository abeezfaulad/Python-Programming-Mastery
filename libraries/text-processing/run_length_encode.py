def run(text: str) -> list[tuple[int, str]]:
    """Encode consecutive repeated characters as (count, character) pairs."""
    if not text:
        return []
    result, previous, count = [], text[0], 1
    for char in text[1:]:
        if char == previous:
            count += 1
        else:
            result.append((count, previous))
            previous, count = char, 1
    result.append((count, previous))
    return result
