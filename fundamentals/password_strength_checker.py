"""Assess basic password composition locally; the input is not stored."""

import string


def assess(password: str) -> tuple[int, list[str]]:
    checks = [
        len(password) >= 12,
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(c in string.punctuation for c in password),
    ]
    advice = [
        msg
        for ok, msg in zip(
            checks,
            [
                "Use 12+ characters.",
                "Add lowercase.",
                "Add uppercase.",
                "Add a digit.",
                "Add a symbol.",
            ],
        )
        if not ok
    ]
    return sum(checks), advice


if __name__ == "__main__":
    score, advice = assess(input("Password to assess (not stored): "))
    print(f"Checks passed: {score}/5")
    print("\n".join(advice) if advice else "All checks passed.")
