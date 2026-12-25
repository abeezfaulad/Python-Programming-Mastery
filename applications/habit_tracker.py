"""Record habit completions in a local JSON file."""

import json
from datetime import date
from pathlib import Path


class HabitTracker:
    def __init__(self, path: str = "habits.json") -> None:
        self.path = Path(path)

    def complete(self, habit: str, day: date | None = None) -> None:
        if not habit.strip():
            raise ValueError("Habit name is required.")
        records = (
            json.loads(self.path.read_text(encoding="utf-8"))
            if self.path.exists()
            else {}
        )
        stamp = (day or date.today()).isoformat()
        records.setdefault(habit.strip(), [])
        if stamp not in records[habit.strip()]:
            records[habit.strip()].append(stamp)
        self.path.write_text(json.dumps(records, indent=2), encoding="utf-8")


if __name__ == "__main__":
    HabitTracker().complete(input("Habit completed today: "))
    print("Saved.")
