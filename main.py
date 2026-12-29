#!/usr/bin/env python3
"""Write the keys' collective one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Blame the little bike key: after being sat on, stabbed into parcels, "
    "and sleeping with a fluffy mint in your coat pocket, we voted to "
    "click the latch and stay on the hook, not jangle round Tesco."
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
