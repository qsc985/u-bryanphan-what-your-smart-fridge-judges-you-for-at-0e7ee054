#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family group-chat message to entry.txt."""

import os
from pathlib import Path

# The fridge speaks first, with no wasted setup: the time, the fourth
# opening, the cold glow and the stared-into shelf all arrive before the
# final-word punchline.
SENTENCE = (
    "2 AM, fourth time he's opened me, same cold glow, same shelf "
    "stared into, still no snack: family, he's not hungry, he's buffering."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} characters"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "sentence must be one line"
    assert SENTENCE.isascii(), "sentence must be plain ASCII"
    assert "2 AM" in SENTENCE, "sentence must mention 2 AM"
    assert "fourth time he's opened me" in SENTENCE, "must name the fourth opening"
    assert SENTENCE.endswith("."), "sentence must end with a full stop"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    assert written == SENTENCE + "\n", "written output does not match the sentence"
    assert len(written.strip().splitlines()) == 1, "output must be a single line"

    print(f"Wrote {len(SENTENCE)} characters to {output_path}:")
    print(SENTENCE)


if __name__ == "__main__":
    main()
