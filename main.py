"""The Fridge Texts at 3AM.

Writes one short line to /output/entry.txt: the text message a fridge
sends its owner at 3am. Dry, slightly needy, and observant about what
goes on in the kitchen after midnight.

The line is fixed, so every run produces byte-identical output.
"""

import os

LINE = (
    "3am. You're eating shredded cheese by the handful in my light "
    "like a raccoon with a mortgage. I pay for that light, you know."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
