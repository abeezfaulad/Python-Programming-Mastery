"""Match MQTT topic filters against concrete topics."""

import json
import sys


def _matches(topic_filter: str, topic: str) -> bool:
    """Return whether an MQTT-style filter matches a topic."""
    filter_levels = topic_filter.split("/")
    topic_levels = topic.split("/")

    for index, level in enumerate(filter_levels):
        if level == "#":
            return index == len(filter_levels) - 1
        if index >= len(topic_levels):
            return False
        if level != "+" and level != topic_levels[index]:
            return False

    return len(filter_levels) == len(topic_levels)


def run(data: dict[str, list[str]]) -> dict[str, list[str]]:
    """Map each valid filter to the topics it matches."""
    topics = data["topics"]
    filters = data["filters"]

    for topic_filter in filters:
        levels = topic_filter.split("/")
        if any("#" in level and level != "#" for level in levels):
            raise ValueError("the # wildcard must occupy an entire topic level")
        if any("+" in level and level != "+" for level in levels):
            raise ValueError("the + wildcard must occupy an entire topic level")
        if "#" in levels[:-1]:
            raise ValueError("the # wildcard must be the final topic level")

    return {
        topic_filter: [topic for topic in topics if _matches(topic_filter, topic)]
        for topic_filter in filters
    }


def main() -> None:
    print(json.dumps(run(json.load(sys.stdin)), indent=2))


if __name__ == "__main__":
    main()
