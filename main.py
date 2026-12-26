"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself a quick shave will make me look awake, then at 7:34 "
    "one side is smooth, the other is a map of where I stopped caring."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
