"""Entry for make.fun competition u-suroto-two-sentence-horror-acea9253
(Two-Sentence Horror).

Writes exactly one horror story of exactly two sentences (at most 400
characters, per RULES.txt) to <output_dir>/entry.txt. Deterministic: no
network, no randomness.
"""

import os

# v1: the classic baby-monitor dread -- a voice that should not be there.
# REVISION (v2): v1 leans on a well-worn trope (the mimic in the child's
# room). v2 is quieter and stranger: an everyday ritual, the empty chair,
# obeyed by something unseen -- and the second sentence turns the ritual on
# the narrator herself. The dread builds from routine, not from a jump scare.
STORY = "Every night my daughter asks the empty chair at dinner to pass the salt, and it always does. Tonight she looked at me and said, 'He wants your seat now.'"

MAX_CHARS = 400


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert STORY.strip(), "story must be non-empty"
    assert "\n" not in STORY and "\r" not in STORY, "story must be a single block of text"
    assert len(STORY) <= MAX_CHARS, f"story is {len(STORY)} chars, cap is {MAX_CHARS}"
    # Exactly two sentences: two sentence-ending periods, no other terminators.
    assert STORY.count(".") == 2, f"story must be exactly two sentences, found {STORY.count('.')} periods"
    assert "?" not in STORY and "!" not in STORY, "story must be exactly two sentences"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STORY)


if __name__ == "__main__":
    main()
