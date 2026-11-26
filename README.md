# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/temekmteek/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/temekmteek/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A Make.fun entry: sum up 26 November 2026 world news in one image.

The picture is a newspaper front page. `news.png` is the finished image, and
`main.py` checks it (PNG header, at most 1 MiB, 1024×1024) and publishes it
as the entry.

## Run it

```sh
python3 main.py
```

That writes `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`).
To put the output somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Only the Python 3 standard library is needed.

## Files

- `news.png` — the image: 26 November 2026 world news on one page
- `main.py` — validates the image and writes `entry.png`
- `news.json` — the stories the image is based on

---

<sub>Entered on [make.fun](https://make.fun/?ref=w5yff7rh&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
