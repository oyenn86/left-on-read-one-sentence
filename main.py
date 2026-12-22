"""Write the left-on-read one-liner for the make.fun bounty entry.

Tiny and deterministic: one sentence to /output/entry.txt, creating the
output directory if needed. No network, no input, no secrets.
"""

import os

# 137 characters, one sentence: the believable mechanism (replying in
# your head) lands first, the embarrassment twist closes it.
LINE = (
    "Sorry — I replied perfectly in my head, my brain stamped it "
    "'sent,' and I've been too embarrassed to follow that masterpiece "
    "with 'oops.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
