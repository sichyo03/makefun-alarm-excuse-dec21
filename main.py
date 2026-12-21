"""Funniest excuse for sleeping through the alarm, muttered half asleep."""
import os

LINE = (
    "I heard it — I thought it was my dream's fire drill, and dream-me "
    "had already evacuated us twice and gone back for the cat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
