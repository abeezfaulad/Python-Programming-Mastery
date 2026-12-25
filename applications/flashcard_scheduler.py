"""Schedule flashcard reviews using a simple spaced-repetition interval."""


class Flashcard:
    """A flashcard with a simple adaptive review interval."""

    def __init__(self, front: str, back: str):
        if not front.strip() or not back.strip():
            raise ValueError("front and back are required")
        self.front = front
        self.back = back
        self.interval_days = 1
        self.ease = 2.5

    def review(self, quality: int) -> int:
        """Record recall quality from 0 to 5 and return the next interval."""
        if (
            not isinstance(quality, int)
            or isinstance(quality, bool)
            or not 0 <= quality <= 5
        ):
            raise ValueError("quality must be an integer from 0 through 5")
        if quality < 3:
            self.interval_days = 1
        elif self.interval_days == 1:
            self.interval_days = 2
        elif self.interval_days == 2:
            self.interval_days = 6
        else:
            self.interval_days = round(self.interval_days * self.ease)
        self.ease = max(
            1.3, self.ease + 0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)
        )
        return self.interval_days


if __name__ == "__main__":
    card = Flashcard("What is a list?", "An ordered mutable collection")
    print(card.review(4))
