import os

LINE = "Bitcoin closes Friday, Dec 18, 2026 at $51,240 because dealer hedging into Friday's $2.3B options expiry pulls spot toward the $52,000 max-pain strike, stopping just short of it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
