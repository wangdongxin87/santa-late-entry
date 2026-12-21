"""Santa's Late Delivery Excuse.

Draft thinking: Santa at a door with an unexpected parcel needs
an excuse that stacks small disasters fast. Reindeer labour
trouble, a technology failure on Rudolph, and one unwelcoming
chimney give three laughs in a single breath.
"""

import os

# Revision: knocking like everyone else is the visual punchline.
LINE = (
    "Sorry I'm late — the reindeer unionized, Rudolph's nose "
    "needed an update, and your chimney said 'no solicitors', "
    "so I had to knock."
)

MAX_CHARS = 140


def main() -> None:
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
