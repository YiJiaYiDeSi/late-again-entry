import os

ENTRY = "I left on time, but my keys staged a protest, my bus ghosted me, and my alarm clock has retired to purely decorative work.\n"

assert len(ENTRY.strip()) <= 160, len(ENTRY.strip())
print(ENTRY, end="")
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except Exception:
    pass
