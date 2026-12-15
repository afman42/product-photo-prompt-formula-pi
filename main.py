#!/usr/bin/env python3
"""The Product Photo Prompt Formula - make.fun entry writer."""

import os


def validate(text: str) -> None:
    text = text.upper()
    for word in ("FORMULA", "EXAMPLE", "PRODUCT", "ANGLE", "LENS", "BACKGROUND", "LIGHT", "SHADOW", "STYLE", "BOTTLE"):
        if word not in text:
            raise ValueError(f"missing word: {word}")
    if text.count("70% OF FRAME") != 2:
        raise ValueError("missing or extra 70% of frame")
    if text.count("EXAMPLE") != 1 or text.count("FORMULA") != 1:
        raise ValueError("duplicate formula or example")


ENTRY_TEXT = (
    'FORMULA: "[PRODUCT: material, colour, distinguishing detail], centred, '
    "70% of frame; ANGLE [45-degree/front/top-down]; LENS [85mm, f/8, sharp "
    "throughout]; BACKGROUND [seamless matte colour/surface]; LIGHT [softbox "
    "left, bounce right, rim light]; SHADOW [soft, direction]; STYLE "
    "[minimal premium/bright playful]; true colour, clean reflections, 1:1; "
    'no hands, props, added text/logos, clutter, warped labels.\n'
    '\n'
    'EXAMPLE: "Matte black aluminium bottle, brushed cap, fine scratch at '
    'base, centred, 70% of frame; 45-degree angle; 85mm, f/8, sharp '
    'throughout; seamless warm-grey paper on matte stone; softbox left, '
    'bounce right, rim light; soft shadow right; minimal premium; true '
    'colour, clean reflections, 1:1; no hands, props, added text/logos, '
    'clutter, warped labels.'
)


def main() -> None:
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert len(ENTRY_TEXT) <= 780, "entry text too long"
    assert len(ENTRY_TEXT.split()) < 120, "entry text over word limit"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
