# The Remote

[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/oliversmith74928-oss/mini-placard-3026-20261201/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/oliversmith74928-oss/mini-placard-3026-20261201/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

A museum wall card from the year 3026, explaining an ordinary 2026 household
object — the television remote control — to future archaeologists, in one
dry, deadpan sentence.

## The entry

> Remote control, 2026: a handheld infrared wand used to command the
> household television from the sofa, its most-used buttons worn smooth by
> thumbs that pressed them without looking while its owner searched, with
> growing urgency, for the one button that would make the noise stop.

## Run

`main.py` (Python standard library only) writes the single-sentence entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

The output is deterministic: two runs produce byte-identical files.
