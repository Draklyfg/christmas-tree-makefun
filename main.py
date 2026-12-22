"""Corner duty, Christmas morning: one sentence from the tree itself."""

import os
from pathlib import Path

# Final grievance: a full night on duty, credit given elsewhere.
corner_shift = (
    "I held 147 baubles, 300 lights and a crooked star all night; "
    "at 6:04 the kids credited a man who used the chimney."
)


def drop_the_sentence() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the line stands on its own.
    (out_dir / "entry.txt").write_text(corner_shift, encoding="utf-8")


if __name__ == "__main__":
    drop_the_sentence()
