#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter (at most 700 characters) to a friend who has
just made their first crypto mistake: one honest lesson, real encouragement.
The letter goes to /output/entry.txt, exactly one text, no trailing newline.
"""

import os

LINE = ("Hey. I know that feeling - the stomach drop when you realize the money is gone "
        "and the mistake was yours, not the market's. Everyone who stays in crypto has a "
        "first one; mine cost me a month's rent and a week of sleep. The lesson that "
        "actually stuck: never put in more than you can watch halve without panicking, "
        "and write down why you bought before you buy. The money is tuition now, not a "
        "loss - it only becomes a loss if you quit before the lesson pays off. You're not "
        "stupid, you're just early in the learning curve. Take a breath, and don't chase "
        "it back tonight.")

# Gate guard: /output/entry.txt must be UTF-8 text of 1 to 700 characters,
# exactly one text, not only whitespace. Fail loudly instead of shipping
# an invalid entry.
if not (1 <= len(LINE) <= 700) or not LINE.strip():
    raise ValueError("entry letter violates the 700-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
