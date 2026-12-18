"""Writes the cold email subject formula entry to the output file."""

import os

PARTS = (
    "Formula: [Name] — [peer] [metric + number]; want the [2-line asset]? ",
    "Example: Maya — Bright Dental cut no-shows 31%; want the 2-line playbook?",
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("".join(PARTS))


if __name__ == "__main__":
    main()
