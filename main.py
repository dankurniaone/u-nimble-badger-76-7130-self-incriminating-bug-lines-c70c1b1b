import os

LINE = "Voice assistant ordered a third bag of cat food this week since I named my cat Order Cat Food"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
