# Volunteer Shift Matcher

Event organisers can use this CLI to fill as many shifts as possible from a list of volunteer availability. Each shift needs one person, and each person can take one shift.

## Skills demonstrated

Python CLI design and bipartite matching. When a shift is taken, the matcher tries to move its current volunteer to another eligible shift so both people can be assigned.

## Setup and sample

Install Python 3.10 or later. No third-party packages are required.

```sh
python3 match.py demo.json
python3 -m unittest -v
```

The synthetic demo contains these availability records.

```json
[
  {"name": "Asha", "shifts": ["morning", "evening"]},
  {"name": "Dev", "shifts": ["evening"]},
  {"name": "Kim", "shifts": []}
]
```

Output:

```json
{
  "assignments": {
    "evening": "Dev",
    "morning": "Asha"
  },
  "unassigned": [
    "Kim"
  ]
}
```

## Limitations

Names and shift labels are case-sensitive. Labels identify shifts with capacity one, and the matcher treats every listed shift as equally acceptable. This recursive implementation is intended for small rosters.

## Resume bullet

Built a Python CLI that maximises volunteer shift coverage with bipartite matching. Tested reassignment of a flexible volunteer and rejection of duplicate roster entries.
