from pathlib import Path

LINE = "I'd spend my last $100 on a proper dinner with my mum, because she's the only investment that never asked for a return."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)
