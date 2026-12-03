import os

ENTRY = "I rang at 7, but your dreams filed a noise complaint, so we settled out of court: one more hour."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
