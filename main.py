"""Write the one-line excuse for being late to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, ten minutes late: my toddler hid my shoe, "
    "then cried because I wasn't wearing it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
