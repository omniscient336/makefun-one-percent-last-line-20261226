"""One last line at one percent battery.
The entry is a single farewell, kept under 160 characters.
"""

import os

LINE = "At 1%, I stop scrolling and start saying goodbye to every open app like it's a season finale."


def main():
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
