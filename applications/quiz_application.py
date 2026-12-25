"""Run a short multiple-choice Python fundamentals quiz."""

QUESTIONS = [
    ("Which keyword defines a function?", ("func", "def", "lambda"), "b"),
    ("Which type is immutable?", ("list", "dict", "tuple"), "c"),
    ("What does len() return?", ("item count", "memory size", "type"), "a"),
]


def run_quiz() -> int:
    score = 0
    for question, options, answer in QUESTIONS:
        print("\n" + question)
        for letter, option in zip("abc", options):
            print(f"{letter}) {option}")
        if input("Answer: ").strip().lower() == answer:
            score += 1
    print(f"Score: {score}/{len(QUESTIONS)}")
    return score


if __name__ == "__main__":
    run_quiz()
