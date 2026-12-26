"""One-line excuse: late because the cat sat on both shoes.

Writes the excuse (1-159 characters, single line) to
/output/entry.txt for the program/v1 harness and prints it.
"""

import os

MAX_LEN = 159

ENTRY = (
    "I swore I'd be early today, but my cat is sitting on both warm "
    "shoes, staring like she heard that promise last night and filed "
    "it under lies."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_LEN, f"entry is {len(ENTRY)} characters"
    assert ENTRY == ENTRY.strip(), "entry has leading or trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
