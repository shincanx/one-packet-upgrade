"""One Packet, One Genius Upgrade — entry 1.

Writes a single vivid sentence (<=180 chars) naming the one upgrade that
turns a packet of instant noodles into a restaurant-grade bowl, to the
output directory only.
"""

import os

ENTRY = (
    "Toast the dry noodle block in sesame oil until the edges crisp, "
    "then cook it in the broth \u2014 half the noodles stay springy, "
    "half turn toasty and nutty."
)

MAX_CHARS = 180  # bounty limit: one vivid sentence, max 180 characters


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, over {MAX_CHARS}"
    assert ENTRY.endswith("."), "entry must be a single complete sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)}-character entry to {path}")


if __name__ == "__main__":
    main()
