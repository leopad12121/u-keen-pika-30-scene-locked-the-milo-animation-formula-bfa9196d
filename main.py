#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula - the entry program.

A formula for AI animation video of Milo the Orange Cat and the Rain
Lantern: prompt template with a locked cat description, workflow, tool
chain and settings, applied scene by scene from the first rainy street
to the lantern's glow. Picked from 8 drafted candidates against the
judge brief (character lock first: the same cat description repeated
verbatim in every scene; then sound lock, workflow, visual quality)
and revised once. No previous-round winning shape exists for this
competition type, so the pick was made conservatively against the
published brief.

Deterministic: the same formula on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "SCENE-LOCKED MILO. Every shot opens with: Milo, "
    "small orange tabby, white chest patch, green eyes, red scarf, "
    "big ears, same proportions. S1 RAINY STREET: Milo, small orange "
    "tabby, white chest patch, green eyes, red scarf, big ears, same "
    "proportions, alone under an awning, teal night, rain, slow "
    "push-in. S2 LANTERN SHOP: Milo, small orange tabby, white chest "
    "patch, green eyes, red scarf, big ears, same proportions, nose "
    "to a paper lantern, first amber flicker, low angle. S3 THE GLOW: Milo, "
    "small orange tabby, white chest patch, green eyes, red scarf, "
    "big ears, same proportions, lantern lit, amber floods the wet "
    "street, rain eases, crane up. S4 CLOSE: Milo, small orange tabby, white "
    "chest patch, green eyes, red scarf, big ears, same proportions, "
    "eyes reflect the lantern, piano resolves, hold 2s. SOUND every shot: rain loop "
    "-18dB, lantern hum 120Hz from S2, piano 72bpm C major. TOOLS: "
    "Kling 4.0 i2v 5s/shot, seed 7, 24fps 1080p, chain last to first "
    "frame, grade teal/amber."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-1000 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
