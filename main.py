from pathlib import Path

LINE = "You sat on me for spare jeans, dragged me on airport floors, hid unwanted mugs, and left me zipped by the door a week: my lining breathes."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="ascii")
print(LINE)
