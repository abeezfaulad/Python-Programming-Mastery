"""Schedule flashcard reviews using a simple spaced-repetition interval.

Run this module directly to see a small example.
"""

class Flashcard:
    def __init__(self, front, back):
        self.front = front
        self.back = back
        self.interval_days = 1
        self.ease = 2.5

    def review(self, quality):
        if not 0 <= quality <= 5:
            raise ValueError('quality must be between 0 and 5')
        if quality < 3:
            self.interval_days = 1
        elif self.interval_days == 1:
            self.interval_days = 1
        elif self.interval_days == 2:
            self.interval_days = 6
        else:
            self.interval_days = round(self.interval_days * self.ease)
        self.ease = max(1.3, self.ease + 0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
        return self.interval_days


if __name__ == "__main__":
    print(card = Flashcard('What is a list?', 'An ordered mutable collection'); card.review(4))
