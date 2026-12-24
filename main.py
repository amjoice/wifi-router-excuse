"""One-line excuse a Wi-Fi router gives for dropping your call."""

import os

LINE = (
    "Sorry, I dropped your call so the smart fridge could judge "
    "your three-day-old leftovers in high definition."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
