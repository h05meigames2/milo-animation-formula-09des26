#!/usr/bin/env python3
"""Milo Animation Formula - make.fun bounty entry generator.

Writes the scene-locked animation formula for "Milo the Orange Cat and
the Rain Lantern" to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness, no clock.
The formula packs a reusable prompt template, character/sound/look
locks, a concrete workflow with settings, and a scene-by-scene
application into the 1000-character gate limit.
"""

import os
import sys

ENTRY = """MILO FORMULA - scene-locked animation
LOCK (paste verbatim in every scene prompt): Milo, orange tabby, amber eyes, white chest, pink nose, kitten proportions, head:body 1:2, same design every shot.
LOOK: 3D Pixar style, teal rainy night, amber lantern glow, palette #1B2A4A/#F5A623/#FFD98A, 24fps, 16:9, slow push-in.
SOUND LOCK: rain loop -18dB + lantern hum 120Hz -24dB + music-box piano, same stems; no dialogue, meows only.
TEMPLATE: '[LOCK] Scene N: [action], [place]. Camera: [move]. Light: [source]. Sound: rain+hum+[cue].'
WORKFLOW: 1) storyboard 6 scenes 2) ref sheet from LOCK 3) keyframes, seed 42, same LOCK 4) image-to-video 5s/scene, motion 0.4 5) upscale 1080p 6) mix per SOUND LOCK 7) check design/palette/hum every shot; re-gen drift.
SCENES: 1 Rainy street: Milo shelters under awning. 2 Alley: follows the glow. 3 Puddle: reflection doubles lantern. 4 Gate: lantern swings, hum swells. 5 Courtyard: Milo reaches for the lantern. 6 Glow: light wraps Milo, rain softens, close-up."""

MAX_CHARS = 1000


def main() -> int:
    text = ENTRY.strip() + "\n"
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry length %d chars outside 1-%d" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
