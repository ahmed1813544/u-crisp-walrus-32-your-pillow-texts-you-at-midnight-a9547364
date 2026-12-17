"""Your Pillow Texts You at Midnight.

A program that writes one short funny line: the message a pillow
would send the person sleeping on it at midnight.

Entry for the make.fun bounty
u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.
"""

import os

LINE = "It's midnight. You've been drooling on me since nine, and I'm still the one holding your head up."
# One line, 97 characters, ending with a period: the pillow's
# complaint lands on the last beat, holding the head up all night.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
