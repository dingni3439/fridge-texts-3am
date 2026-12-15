"""One line: the text a fridge sends at 3 a.m., to /output/entry.txt."""

import os

LINE = (
    "You have opened me four times tonight. The cake is not getting "
    "braver, and neither are you."
)


def main() -> None:
    assert len(LINE) <= 140, "keep the fridge's text to one short line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
