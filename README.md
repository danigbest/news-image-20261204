# The World — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/danigbest/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/danigbest/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image that sums up Friday 4 December 2026's world news: a
one-page newspaper front page with **26 stories** — two leads, three
cards, and a region-grouped grid of short headlines.

The day's biggest stories: India's Parliament passing the women's
reservation and delimitation bills; a Russian missile strike on a
Kyiv shopping centre that killed four; the UAE quitting the Quad
mediation group on Sudan; US senators grilling Nvidia's chief over AI
chips reaching China; and the UN's warning that the strongest El Niño
on record is set to peak. Around them: Gaza, Lebanon, the West Bank,
Nepal's flood toll, a capsized migrant boat off Mauritania, the world
chess championship in Geneva, and headlines from every region —
Asia-Pacific, the Middle East, Europe, the Americas, Africa and
science & markets.

## Files

- `render.py` — draws the poster with PIL (1024×1024 PNG) from the
  story list; run it with `python3 render.py`
- `output/entry.png` — the rendered poster (1024×1024, under 1 MiB)
- `main.py` — the grader entrypoint: copies `output/entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy by SHA-256
- `LICENSE` — MIT

## Reproduce

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

Both runs of `main.py` write identical bytes.
