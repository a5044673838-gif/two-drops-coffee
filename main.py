"""Write a polite passive-aggressive coffee-machine note to /output/entry.txt.

Joke mechanics: the note opens with sincere-sounding gratitude, then
redefines the two leftover drops as a deliberate gift. The sting lands
in the contrast between the tiny "gift" (aroma only) and the real
work dumped on the next person (brewing a full pot for everyone),
framed as an "honor" they have been granted. The closing "We are
all so grateful." is the polite knife twist: the whole office
thanking you in unison, so warm it can only be read as its opposite.
"""

import os

ENTRY = (
    "Thank you for leaving two drops: the next person gets the aroma "
    "of coffee, plus the honor of brewing a full pot for everyone. "
    "We are all so grateful."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
