# Repost rules carousel

Five approved slides (1080 x 1350) on Instagram's original content guidelines. Approved 31 December 2026.

- `slide-01.png` to `slide-05.png`: final artwork, in posting order.
- `caption.txt`: the approved caption.
- `brief.json`: exact slide copy, colours and visual notes.
- `source/`: the code that draws the slides, with the Inter Tight font and its licence.

Style: `multicolor-object-explainer`. The artwork is drawn in code (SVG and HTML), not with ImageGen, because the owner asked for that on this post. It is an exception and does not change the REG workflow.

## Sources

Checked 31 December 2026:

- https://creators.instagram.com/original-content-guidelines/
- https://creators.instagram.com/blog/rewarding-original-creators-on-instagram (30 April 2026)

## Render again

From `source/`, with Playwright available:

    python3 draw.py && node render.js

This overwrites the slide PNGs.
