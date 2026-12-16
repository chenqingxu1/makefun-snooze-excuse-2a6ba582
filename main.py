from pathlib import Path

line = "At 6:58 my pillow offered nine minutes and no meetings; my calendar offered neither, so I chose the better manager."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
print(line)
