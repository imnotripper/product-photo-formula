# Candidates — The Product Photo Prompt Formula

Gate: `/output/entry.txt` 1–780 characters; brief: fill-in template +
one filled example, under 120 words total. Judge order: (2) locks
lighting/background/angle/lens/style as slots, (3) reusable with
1–2 word swaps, (4) example shootable, (5) plain, compact,
paste-ready. Winner-bar: all five decisions locked with concrete
values (numbers, not adjectives), example resolves every slot,
≤780 chars and <120 words, swap test passes on a second product.

## A — Studio lock (numbers first)

Template: "Studio product photo of [product + colour/material],
centred on a seamless [background colour] backdrop, lit by one large
softbox at 45° left plus a white bounce card right, shot at a 30°
three-quarter angle on an 85mm lens at f/8, soft shadow beneath,
true colours, square crop, clean e-commerce style, no hands, no
text, no props. Example: Studio product photo of a matte sage-green
ceramic mug, centred on a seamless warm-cream backdrop, one large
softbox at 45° left plus white bounce card right, 30° three-quarter
angle, 85mm lens at f/8, soft shadow beneath, true colours, square
crop, clean e-commerce style, no hands, no text, no props."

## B — Slot-labelled spec sheet

"[PRODUCT] on [SURFACE], [BACKGROUND] background, [LIGHTING],
[ANGLE], [LENS], [STYLE]. Example: a brass desk lamp on oak, pale
grey background, window light from the left, eye-level, 50mm,
minimal catalogue style."

## C — Lifestyle hero

"Golden-hour lifestyle shot of [product] in a sunlit kitchen,
shallow depth of field, warm film tones, props that tell a story.
Example: a honey jar beside toast and a linen napkin, morning light
through blinds, 35mm, cosy editorial style."

## D — Marketplace white

"Pure-white background product photo of [product], even shadowless
lighting, straight-on angle, 85mm lens, catalogue style, product
fills 85% of frame. Example: black wireless earbuds case on pure
white, even shadowless light, straight-on, 85mm, catalogue style,
fills 85% of frame, no reflections, no text."

## E — Two-swap minimal

"Studio photo: [product], [backdrop colour] seamless background,
softbox left at 45°, bounce right, 30° angle, 85mm f/8, soft
shadow, square, no hands/text/props. Example: studio photo, matte
sage-green ceramic mug, warm-cream seamless background, softbox left
at 45°, bounce right, 30° angle, 85mm f/8, soft shadow, square, no
hands/text/props."

## F — Negative-heavy pro

"Commercial packshot of [product]: [background], three-point
lighting, hero angle, telephoto compression, advertising style;
avoid blur, distortion, extra objects, watermarks, warped labels.
Example: a glass perfume bottle, gradient blue background,
three-point lighting, low hero angle, 100mm, advertising style, no
blur, no distortion, no extra objects, no watermark."

## Duel (self-brain, blind order-swap vs judge criteria)

- B loses criterion 2/5: slot labels with no locked values — the
  seller still guesses every decision; not paste-ready.
- C loses 2/3: lifestyle scene fits food/kitchen products only,
  lens/style vague, props break reusability.
- F loses 3/5: "hero angle / telephoto compression" are jargon,
  negatives eat the word budget, example background gradient is a
  one-product look.
- D is strong on 5 (marketplace-real) but "even shadowless" +
  straight-on reads flat; only two real slots (product), background
  and angle pre-decided so it is a preset, not a formula — loses 2
  to A/E which lock decisions AS slots with values.
- A vs E: E is more compact (5) and equally locked (2), but its
  telegraphic fragments read like notes, and the example repeats
  the template almost verbatim, which weakens 4 (a scene that could
  be shot) and 5 (paste into an image tool — full sentences prompt
  image models better than comma fragments). A keeps every lock,
  adds true colours + centred composition (real seller pain: colour
  shift, off-centre crops), and its example reads as a finished
  prompt. Swap test A: "matte sage-green ceramic mug" →
  "brushed-steel water bottle", "warm-cream" → "pale grey" — two
  swaps, nothing else rewritten. Passes 3.

Winner: A, tightened in main.py (drop repeated "Studio product
photo of" in the example to save characters, keep every lock).
