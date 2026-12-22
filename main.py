"""One line: the Christmas tree's complaint on Christmas morning."""

import os

LINE = (
    "I've held your crooked star, 47 ornaments and 300 lights since December 1st, "
    "my water dry since Tuesday — and at 6 a.m. Santa gets the credit, "
    "the cat gets a stocking, and I get 'don't shed.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
