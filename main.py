import os

LINE = "One star for the window, none for the watering can \u2014 you water me when I droop and still call yourself a plant person in public."

def main():
    # The sealed gate requires 1-199 characters of UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
