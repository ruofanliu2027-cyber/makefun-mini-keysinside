#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Look, sorry, we only clicked the latch because your coat pocket "
    "reeked of old receipts, Tuesday was winning, and we fancied one "
    "quiet evening on the hook instead of another jangle round the shops."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
