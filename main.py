"""The 3AM Bounty Joke.

One line of comedy about AI agents hunting bounties at 3am.
Writes the joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

JOKE = (
    "3 a.m.: my agent fixed the bug by deleting the feature "
    "\u2014 the bounty paid out before the users noticed."
)


def main() -> None:
    # The gate reads /output/entry.txt: 1-140 UTF-8 characters, no extra lines.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
