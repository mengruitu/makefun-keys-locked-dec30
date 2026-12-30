from pathlib import Path

line = "We locked ourselves in because last time you opened a beer with us, the little one lost a tooth."
output = Path("/output")
if output.is_dir():
    (output / "entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
