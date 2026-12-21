"""Santa's late delivery excuse.

Thinking in this rebuild: Santa is standing at a door with an
unexpected parcel, so the excuse must stack small disasters fast
enough to sound breathless. Reindeer labour trouble opens it, a
technology failure on Rudolph's nose escalates it, and a chimney
that says no solicitors forces the visual punchline: Santa had
to knock like everybody else.
"""

import os

LINE = (
    "Sorry I'm late — the reindeer unionized, Rudolph's nose "
    "needed a software update, and your chimney said 'no solicitors' — "
    "so I knocked."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    assert 0 < len(line) <= MAX_CHARS, f"{len(line)} chars over {MAX_CHARS}"
    assert "\n" not in line, "entry must stay on a single line"
    assert line.endswith("knocked."), "end on the doorstep punchline"


def main() -> None:
    line = " ".join(LINE.split())
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
