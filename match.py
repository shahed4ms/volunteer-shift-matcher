"""Assign volunteers to shifts using their availability."""

import argparse
import json
from pathlib import Path


def assign(volunteers: dict[str, list[str]]) -> dict[str, str]:
    """Return a maximum matching, keyed by shift."""
    by_shift: dict[str, str] = {}

    def place(volunteer: str, visited: set[str]) -> bool:
        for shift in sorted(volunteers[volunteer]):
            if shift in visited:
                continue
            visited.add(shift)
            current = by_shift.get(shift)
            if current is None or place(current, visited):
                by_shift[shift] = volunteer
                return True
        return False

    for volunteer in sorted(volunteers):
        place(volunteer, set())
    return by_shift


def read_roster(path: Path) -> dict[str, list[str]]:
    records = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("expected a list of volunteers")
    roster = {}
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("each volunteer must be an object")
        name = record.get("name")
        shifts = record.get("shifts")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("each volunteer needs a nonempty name")
        if not isinstance(shifts, list) or any(
            not isinstance(shift, str) or not shift.strip() for shift in shifts
        ):
            raise ValueError(f"{name}: shifts must be a list of nonempty strings")
        if name in roster:
            raise ValueError(f"duplicate volunteer: {name}")
        roster[name] = shifts
    return roster


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster", type=Path)
    args = parser.parse_args()
    try:
        volunteers = read_roster(args.roster)
        assignments = assign(volunteers)
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    report = {
        "assignments": dict(sorted(assignments.items())),
        "unassigned": sorted(volunteers.keys() - set(assignments.values())),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
