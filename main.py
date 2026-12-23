"""Write the one-line late excuse (70 chars) to /output/entry.txt.

Ready on time, undone by keys that chose the couch as their new home.
"""

import os

LINE = "I was ready on time; then my keys started a new life inside the couch."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
