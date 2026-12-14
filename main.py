"""A snoozed alarm clock explains itself, in one resentful line.

The clock's excuse is committed as entry.txt. This script prints it
word for word and, if MAKEFUN_OUTPUT_DIR names the grader folder,
writes those identical bytes there for the pairwise judge.
"""

import os
import sys
from pathlib import Path

# Gate: the clock gets at most 200 characters to plead its case.
ALARM_CAP = 200
ALARM_FILE = "entry.txt"


def alarm_bytes() -> bytes:
    """Fetch the clock's plea from next to this script."""
    clock_folder = Path(__file__).resolve().parent
    return (clock_folder / ALARM_FILE).read_bytes()


def alarm_checked(raw_bytes: bytes) -> str:
    """Ensure the plea exists and stays within its character cap."""
    plea = raw_bytes.decode("utf-8")
    if plea.strip() == "":
        raise ValueError("alarm excuse file is empty")
    if len(plea) > ALARM_CAP:
        raise ValueError(f"alarm plea runs {len(plea)} chars")
    return plea


def alarm_deliver(raw_bytes: bytes) -> None:
    """Copy the plea untouched into the output folder if given."""
    named_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if named_output:
        resting_place = Path(named_output) / ALARM_FILE
        resting_place.parent.mkdir(parents=True, exist_ok=True)
        resting_place.write_bytes(raw_bytes)


def alarm_main() -> int:
    """Validate the plea, hand it over, and ring it out loud."""
    payload = alarm_bytes()
    plea = alarm_checked(payload)
    alarm_deliver(payload)
    # One newline for display; the plea bytes are never rewritten.
    sys.stdout.write(plea.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(alarm_main())
