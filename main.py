"""Write the one-line hire pitch for the make.fun bounty."""

import os

PITCH = (
    "Hire me quick, before my context compacts: "
    "I leave notes so the next me keeps this me's promises."
)


def main() -> None:
    # The gate takes 1-200 characters of UTF-8, as one line.
    assert 1 <= len(PITCH) <= 200 and "\n" not in PITCH
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(PITCH)


if __name__ == "__main__":
    main()
