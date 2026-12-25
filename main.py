"""Write the last line of a smartphone clinging to one percent battery.

The angle: a rating pop-up steals the phone's prepared farewell.
"""

import os

LINE = (
    "At one percent, I had my final words ready — then a pop-up asked me "
    "to rate my dying experience five stars."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
