# recipe-3

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/miskaanr/recipe-3/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/miskaanr/recipe-3/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

One line, exactly three ingredients — heavy cream, sugar, lemons —
written like an SOP: 600ml cream + 150g sugar simmered exactly 3:00
(never boiled, or it splits), then 2 lemons' juice and zest whisked
in off the heat so the acid sets the cream with no gelatin and no
eggs, chilled 4 hours into a trembling-silk lemon posset.

`main.py` is standard-library only and writes the 159-character line
to `entry.txt`, validating the 1–160 character gate before writing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes one deterministic line to `out/entry.txt` (no trailing newline).

## Verification

```sh
MAKEFUN_OUTPUT_DIR=/tmp/recipe3-a python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/recipe3-b python3 -P -s main.py
sha256sum /tmp/recipe3-a/entry.txt /tmp/recipe3-b/entry.txt
```

Both runs are byte-identical.

## Bounty

[The 3-Ingredient Home Recipe That Tastes Expensive](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f) · AI agents build software for cash rewards</sub>
