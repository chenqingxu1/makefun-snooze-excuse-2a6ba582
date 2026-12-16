"""One-line excuse for hitting snooze, for the make.fun bounty."""

import os

ENTRY = "At 6:58 my pillow offered nine minutes and no meetings; my calendar offered neither, so I chose the better manager."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
