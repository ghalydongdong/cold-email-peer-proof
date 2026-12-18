#!/usr/bin/env python3
"""u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68 entry: specific first beat, intent-reversal second beat, compressed."""
from pathlib import Path
PARTS=('Formula: [Name] — [peer] [metric + number]; want the [2-line asset]? ', 'Example: Maya — Bright Dental cut no-shows 31%; want the 2-line playbook?')
def emit():
    out=Path("/output/entry.txt")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__":
    emit()
