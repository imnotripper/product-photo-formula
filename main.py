#!/usr/bin/env python3
"""Write the entry for make.fun slug
u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.

The brief: one reusable fill-in prompt formula plus one filled
example that turns any small product into a studio-quality
e-commerce photo, under 120 words. The judge weighs, in order:
every photographic decision locked as a slot (lighting, background,
camera angle, lens, style), reusability with one or two word swaps,
a filled example that could actually be shot, and plain compact
paste-ready wording.

Gate: /output/entry.txt must be UTF-8 text of 1 to 780 characters,
not only whitespace. This program validates the entry against that
gate and the 120-word brief, writes it with no trailing newline,
then reads it back and verifies it byte-for-byte.
"""

import os
import sys

ENTRY = (
    "Template: Studio product photo of [product + colour/material], "
    "centred and filling most of the frame on a seamless [backdrop "
    "colour] background, one large "
    "softbox at 45° left plus a white bounce card right, 30° "
    "three-quarter angle, 85mm lens at f/8, soft shadow beneath, "
    "true colours, square crop, clean e-commerce style, no hands, "
    "no text, no props. Example: a matte sage-green ceramic mug, "
    "centred and filling most of the frame on a seamless warm-cream "
    "background, softbox 45° left, white "
    "bounce right, 30° three-quarter angle, 85mm at f/8, soft "
    "shadow, true colours, square crop, clean e-commerce style, "
    "no hands, no text, no props."
)

MAX_CHARS = 780
MAX_WORDS = 120


def main() -> int:
    chars = len(ENTRY)
    words = len(ENTRY.split())
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if not 1 <= chars <= MAX_CHARS:
        print(f"entry is {chars} chars, gate is 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if words >= MAX_WORDS:
        print(f"entry is {words} words, brief is under {MAX_WORDS}",
              file=sys.stderr)
        return 1
    # Every photographic decision the judge names must be locked,
    # in both the template and the filled example alike.
    for lock in ("softbox", "background", "angle", "85mm", "style",
                 "no hands", "no text", "no props"):
        if ENTRY.count(lock) < 2:
            print(f"decision not locked in both halves: {lock}",
                  file=sys.stderr)
            return 1
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(out, encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {out}: {chars} chars, {words} words, verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
