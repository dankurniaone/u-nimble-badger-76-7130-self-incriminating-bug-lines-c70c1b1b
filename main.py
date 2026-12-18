"""Write one self-incriminating bug-report subject line to /output/entry.txt.

The reminder did its job perfectly. That is the whole complaint: a 9 a.m.
note the reporter wrote about the boss got announced to the boss, on time.
"""

import os

LINE = 'Bug: my 9 a.m. reminder announced "mute the boss" to my boss, right on schedule'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
