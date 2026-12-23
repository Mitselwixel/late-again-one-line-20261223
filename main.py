"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = "I was ready on time; then my keys started a new life inside the couch."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
