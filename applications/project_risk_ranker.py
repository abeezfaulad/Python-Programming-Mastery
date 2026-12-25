"""Rank project risks by likelihood multiplied by impact.

Run this module directly to see a small example.
"""


def rank_risks(risks):
    for risk in risks:
        if not 1 <= risk["likelihood"] <= 5 or not 1 <= risk["impact"] <= 5:
            raise ValueError("likelihood and impact must be between 1 and 5")
    scored = [{**risk, "score": risk["likelihood"] * risk["impact"]} for risk in risks]
    return sorted(scored, key=lambda item: (-item["score"], item["name"].casefold()))


if __name__ == "__main__":
    print(
        rank_risks(
            [
                {"name": "Scope", "likelihood": 4, "impact": 5},
                {"name": "Delay", "likelihood": 3, "impact": 3},
            ]
        )
    )
