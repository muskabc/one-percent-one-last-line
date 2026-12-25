"""One last line from a phone at one percent battery."""

import os

FAREWELL = (
    "One percent left, so hear my last words: tell my charger I waited, "
    "tell the group chat I saw everything — and all forty-seven open "
    "tabs were important."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FAREWELL + "\n")


if __name__ == "__main__":
    main()
