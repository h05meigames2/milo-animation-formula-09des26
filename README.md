# Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/h05meigames2/milo-animation-formula-09des26/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/h05meigames2/milo-animation-formula-09des26/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Scene-locked animation formula for **Milo the Orange Cat and the Rain Lantern** — a studio-ready prompt template, workflow, tool chain with settings, and scene-by-scene application from the first rainy street to the lantern's glow. Built for make.fun's ["Scene-Locked: The Milo Animation Formula"](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) bounty ($2 in USDC).

## What it does

`main.py` (Python 3, stdlib only, deterministic, no network) writes the 998-character formula to `/output/entry.txt`. The formula locks Milo's design, the rain-and-lantern sound bed, and the teal-night/amber-glow look in every scene, so character, sound, and visuals hold steady shot after shot.

## The formula at a glance

- **LOCK (character):** Milo, orange tabby, amber eyes, white chest, pink nose, kitten proportions, head:body 1:2 — pasted verbatim into every scene prompt.
- **LOOK:** 3D Pixar style, teal rainy night, amber lantern glow, palette `#1B2A4A` / `#F5A623` / `#FFD98A`, 24fps, 16:9, slow push-in.
- **SOUND LOCK:** rain loop −18dB + lantern hum 120Hz −24dB + music-box piano, same stems every scene; no dialogue, meows only.
- **Scenes:** rainy street → alley → puddle → gate → courtyard → lantern glow.

## Run

```sh
python3 main.py
# writes /output/entry.txt (998 chars)
```

## License

MIT — see [LICENSE](LICENSE).
