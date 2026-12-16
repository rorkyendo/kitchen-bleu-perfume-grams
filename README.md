# Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/rorkyendo/kitchen-bleu-perfume-grams/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/rorkyendo/kitchen-bleu-perfume-grams/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

One short DIY perfume recipe, entered in the make.fun bounty
[Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d).
It is an original inspired-by blend, not the proprietary formula.

A 30.0 g batch at 18% strength, every weight measurable on a 0.1 g
kitchen scale: lemon 1.2 g and mint 0.6 g on top, grapefruit 1.0 g
and ginger 0.6 g in the heart, cedarwood 0.9 g, sandalwood 0.7 g
and incense 0.4 g in the base (oils 5.4 g), plus 24.6 g perfumer's
alcohol. The base outweighs the top so the woody incense dry-down
anchors the citrus-mint opening. Mixing order (base, heart, top,
alcohol last), a 14-day dark maceration with daily shaking the first
week, coffee-filter decanting, and a 24-hour inner-elbow patch test
are all in the entry text (791 characters, inside the 800 gate).

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py # local test
cat out/entry.txt
```

No dependencies, no network. Python 3, standard library only.
`main.py` asserts the gram weights sum to 30.0 g at 18% strength and
that the text fits the character gate before writing it.

## Layout

```text
main.py                 entrypoint: writes the recipe to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
