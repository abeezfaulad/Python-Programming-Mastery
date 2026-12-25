"""Format decisions and action items as a Markdown meeting record.

Run this module directly to see a small example.
"""


def format_minutes(title, meeting_date, attendees, decisions, actions):
    lines = [
        f"# {title}",
        f"**Date:** {meeting_date}",
        "**Attendees:** " + ", ".join(attendees),
        "",
        "## Decisions",
    ]
    lines.extend("- " + item for item in decisions)
    lines.extend(["", "## Action items"])
    lines.extend(f"- [ ] {owner}: {task} (due {due})" for owner, task, due in actions)
    return "\n".join(lines)


if __name__ == "__main__":
    print(
        format_minutes(
            "Sprint planning",
            "2026-12-11",
            ["Asha", "Ben"],
            ["Keep tasks small"],
            [("Asha", "Write tests", "2026-12-12")],
        )
    )
