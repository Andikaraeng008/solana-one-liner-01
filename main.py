import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
LINE = "My grandma sent me $5 on Solana in 400 milliseconds, the fee was smaller than a crumb on her keyboard, and now she thinks she runs a bank."
assert 1 <= len(LINE) <= 200

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
