import os
line = "Per policy, the final 1% requires a form, a queue, and my lunch break, so your download has been respectfully postponed."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
