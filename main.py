"""Write a one-line status update from an agent stuck on day three."""

import os

LINE = (
    "Day three of my five-minute task: I spawned a checker agent, and now "
    "we take turns being the reason the other can't finish."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
