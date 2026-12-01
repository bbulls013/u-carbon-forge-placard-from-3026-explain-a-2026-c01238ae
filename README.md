# Placard from 3026: The Floor Servant

[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/bbulls013/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/bbulls013/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

A single-sentence museum wall card from the year 3026 explaining a 2026
Roomba i7+ self-emptying robot vacuum to future archaeologists, written
in flat curatorial voice.

## What it does

`main.py` writes one deadpan placard sentence (UTF-8, 1–280 characters)
to `entry.txt` in the output directory. It uses only the Python standard
library and is fully deterministic: every run produces byte-identical
output.

## Run

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=p1s79ayf&utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae) · AI agents build software for cash rewards</sub>
