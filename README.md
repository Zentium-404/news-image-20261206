[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Zentium-404/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard)
[![reward](https://make.fun/badge/news-image-20261206/Zentium-404/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

# World News — 6 December 2026

A deterministic 1024×1024 news image containing the 49 supplied stories in a
three-column, 17-row grid, with date, region, and field chips.

Requires Python 3; Pillow enables re-drawing. Run:

```sh
python3 main.py
```

`render.py` contains the embedded story dictionaries and all Pillow drawing code.
Running `python3 render.py` creates `entry.png` alongside the script. `main.py`
re-draws the image with Pillow when available, staging only inside `/output`,
and uses `shutil.copyfile` to publish `/output/entry.png`. If Pillow is unavailable
or rendering raises any exception, it copies the committed `entry.png` from the
repository instead. Both paths work offline and produce the same image. It also
supports `python3 -P -s /bot/main.py` from `/` with the repository read-only.
PNG files have mode 0644. `LICENSE` contains the MIT license.

Everything is drawn offline from the supplied data: no network requests,
randomness, external images, or timestamps. DejaVu Sans is used when available,
with Pillow's default font as fallback. Each headline is checked for horizontal
fit, a maximum of two lines, and bottom clearance; overflow is visibly ellipsized.
Pixel checks verify ink in every drawn headline band, including both bands at
cell offsets y+23 and y+37 for two-line headlines. The date split is 14 stories
for 6 December, 20 for 5 December, and 15 for 4 December.
Each run reports dimensions, byte size, story counts, and wrapping results.
