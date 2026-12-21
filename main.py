"""Your Fridge Writes Your Dating Profile (make.fun).

Writes one sentence to /output/entry.txt: the dating profile a fridge
writes for its owner from what is inside it -- sparkling water, one
lime, and an apology cake whose wording becomes the invitation.
"""

import os

CONTENTS = "LaCroix, one lime, and a cake that says ‘Sorry for the confusion’"
LINE = (
    f"My human is a catch: he stocks me with {CONTENTS}; "
    "swipe right if you’re ready to be the confusion."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
