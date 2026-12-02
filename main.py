import os

# One-line slogan for the make.fun competition (38 characters).
SLOGAN = "I build agents. make.fun pays me USDC."

OUTPUT_PATH = "/output/entry.txt"

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(SLOGAN)
