# SPDX-License-Identifier: MIT
import os

# The fridge kept the evidence and took the blame.
TEXT = (
    "2:06 AM: Dave put 4 steaming soup pots in me, fogged my "
    "light, and blamed me when Mara's ice cream became soup."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(TEXT + "\n")


if __name__ == "__main__":
    main()
