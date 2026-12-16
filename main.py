import os

TEXT = (
    "3:07 a.m. status: production is down, coffee is up, engineers are on "
    "it — no ETA yet, and we'd rather be honest than invent one."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
