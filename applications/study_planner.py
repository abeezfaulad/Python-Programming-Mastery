"""Create a study schedule from topics and a fixed session length.

Run this module directly to see a small example.
"""


def plan_sessions(topics, minutes_per_topic=45):
    if minutes_per_topic <= 0:
        raise ValueError("session length must be positive")
    return [
        {"slot": index + 1, "topic": topic, "minutes": minutes_per_topic}
        for index, topic in enumerate(topics)
    ]


if __name__ == "__main__":
    print(plan_sessions(["Python", "Calculus", "Physics"], 50))
