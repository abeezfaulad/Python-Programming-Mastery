"""Convert a percentage score into a letter grade."""


def letter_grade(score: float) -> str:
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")
    return (
        "A"
        if score >= 90
        else "B"
        if score >= 80
        else "C"
        if score >= 70
        else "D"
        if score >= 60
        else "F"
    )


if __name__ == "__main__":
    try:
        print(letter_grade(float(input("Score (0-100): "))))
    except ValueError as error:
        print(error)
