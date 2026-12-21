"""Funniest excuse for sleeping through the alarm, muttered half asleep."""
import os

# Half-asleep logic: convincing the alarm it knocked on the wrong house.

LINE = (
    "I did wake up, briefly, to tell the alarm it had the wrong house — and it believed me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
