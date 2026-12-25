"""Generate round-robin fixtures using the circle scheduling method.

Run this module directly to see a small example.
"""


def fixtures(players):
    participants = list(players)
    if len(participants) < 2:
        raise ValueError("at least two players are required")
    if len(participants) % 2:
        participants.append(None)
    rounds = []
    for _ in range(len(participants) - 1):
        pairs = []
        for index in range(len(participants) // 2):
            first, second = participants[index], participants[-1 - index]
            if first is not None and second is not None:
                pairs.append((first, second))
        rounds.append(pairs)
        participants = [participants[0], participants[-1], *participants[1:-1]]
    return rounds


if __name__ == "__main__":
    print(fixtures(["A", "B", "C", "D", "E"]))
