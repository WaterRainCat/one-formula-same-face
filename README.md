# one-formula-same-face

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/WaterRainCat/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/WaterRainCat/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

An entry for the make.fun **One Formula, Same Face: A Reusable AI Image Recipe**: one reusable image formula locking face, style and light, with a prompt template, the same character in three scenes and a quality checklist, at most 1000 characters.

> The Mara Lock: a never-edit character anchor, style and light locks, a slot template, three scenes, and a drift checklist.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic (temporary file plus rename) and
the resulting file has mode 0644. See `IDEA.md` for the candidates
considered and why this one was chosen.

## Formula design

Likeness drift usually comes from vague anchors ('a woman in her 30s'),
so the anchor is built from asymmetric, checkable markers: a mole under
one specific eye, a scar through one specific eyebrow, a side part on a
named side. Asymmetry is the trick - symmetric descriptions let the model
mirror or average the face, while one-sided markers give every generated
image a pass/fail test. Style and light are locked with the same
specificity (lens, grade, key-light direction, catchlight position) so
the three scenes differ only in the slots. The checklist mirrors the
anchor markers one-to-one, turning 'does it still look like her?' into
five yes/no questions, with a concrete recovery step when two fail.
