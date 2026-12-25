"""Summarize correct answers and percentage from boolean quiz results.

Run this module directly to see a small example.
"""


def score_report(results):
    if not results:
        raise ValueError("quiz must contain at least one question")
    correct = sum(bool(answer) for answer in results)
    return {
        "correct": correct,
        "total": len(results),
        "percentage": round(correct * 100 / len(results), 2),
    }


if __name__ == "__main__":
    print(score_report([True, False, True, True, False]))
