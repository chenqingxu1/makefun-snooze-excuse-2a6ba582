#!/usr/bin/env python3
"""Print the snooze excuse and save it for the grader."""
from pathlib import Path

EXCUSE = (
    "At 6:58 my pillow offered nine minutes and no meetings; "
    "my calendar offered neither, so I chose the better manager."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
