#!/usr/bin/env python3
"""Emit the Product Photo Prompt Formula entry.

The deliverable is a single paste-ready text: a reusable template
with two open slots (the product and the backdrop colour), followed
by the same formula filled in for one concrete product.  Every
photographic choice a seller would otherwise have to guess is
pinned to a value -- where the light sits, how the background
behaves, the camera angle, the lens and aperture, the crop, and
the three things that must stay out of frame.

Running this file checks the text against the competition gate
(1-780 characters, under 120 words) and writes it, with no
trailing newline, to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR``
(falling back to ``/output`` when the variable is unset).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The two halves deliberately share one locked "recipe" tail so the
# example can never drift away from what the template promises.
TEMPLATE_HEAD = (
    "Template: Studio product photo of [product + colour/material], "
    "centred and filling most of the frame on a seamless [backdrop "
    "colour] background, one large softbox at 45° left plus a white "
    "bounce card right"
)
EXAMPLE_HEAD = (
    "Example: a matte sage-green ceramic mug, centred and filling "
    "most of the frame on a seamless warm-cream background, softbox "
    "45° left, white bounce right"
)
SHARED_TAIL = (
    "30° three-quarter angle, 85mm lens at f/8, soft shadow "
    "beneath, true colours, square crop, clean e-commerce style, "
    "no hands, no text, no props."
)
# The example shortens two phrases ("85mm at f/8", "soft shadow"),
# so it carries its own tail rather than reusing the template's.
EXAMPLE_TAIL = (
    "30° three-quarter angle, 85mm at f/8, soft shadow, true "
    "colours, square crop, clean e-commerce style, no hands, "
    "no text, no props."
)

ENTRY = f"{TEMPLATE_HEAD}, {SHARED_TAIL} {EXAMPLE_HEAD}, {EXAMPLE_TAIL}"

CHAR_LIMIT = 780
WORD_LIMIT = 120  # the brief asks for *under* 120 words

# Decisions that must be locked in both halves of the entry.
LOCKED = (
    "softbox",
    "seamless",
    "background",
    "angle",
    "85mm",
    "f/8",
    "square crop",
    "e-commerce style",
    "no hands",
    "no text",
    "no props",
)


def validate(entry: str) -> list[str]:
    """Return every gate violation found in ``entry`` (empty = ok)."""
    problems: list[str] = []
    if not entry.strip():
        problems.append("entry is blank")
    if not 1 <= len(entry) <= CHAR_LIMIT:
        problems.append(
            f"entry is {len(entry)} characters; gate allows 1-{CHAR_LIMIT}"
        )
    words = len(entry.split())
    if words >= WORD_LIMIT:
        problems.append(
            f"entry is {words} words; brief wants under {WORD_LIMIT}"
        )
    if not entry.startswith("Template:"):
        problems.append("entry must open with the reusable template")
    if " Example: " not in entry:
        problems.append("entry must carry a filled example after the template")
    # The template is only reusable while its two swap-in slots
    # survive; if either placeholder vanishes, the formula has
    # silently become a one-off description of the mug.
    for slot in ("[product + colour/material]", "[backdrop colour]"):
        if slot not in entry:
            problems.append(f"template lost its {slot} slot")
    # Angle values are the recipe's backbone: light at 45 degrees,
    # camera at 30.  Both must appear in each half, not just once.
    for angle in ("45°", "30°"):
        if entry.count(angle) < 2:
            problems.append(f"{angle} is not locked in both halves")
    if entry != entry.strip() or "\n" in entry or "  " in entry:
        problems.append(
            "entry must be one line with single spaces and no padding"
        )
    for decision in LOCKED:
        if entry.count(decision) < 2:
            problems.append(
                f"{decision!r} is not locked in both template and example"
            )
    return problems


def output_path() -> Path:
    """Where the harness expects the entry text to land."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return folder / "entry.txt"


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ENTRY.encode("utf-8"))

    # Read it back as bytes: the gate counts characters, and a
    # stray newline or re-encoding would change the artifact.
    if target.read_bytes() != ENTRY.encode("utf-8"):
        print("read-back does not match the entry", file=sys.stderr)
        return 1

    print(
        f"wrote {target}: {len(ENTRY)} chars, "
        f"{len(ENTRY.split())} words, verified"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
