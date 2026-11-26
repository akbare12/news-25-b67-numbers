# news-image-20261125 — b67 numbers

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b67-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b67-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image summing up the world's news of **Wednesday 25 November 2026**:
50 stories across 10 regions — Trump tariffs on 14 partners, the Kospi's
6.2% crash, and the first foreign astronaut aboard Tiangong lead the page.
The numbers variant leads with the day's biggest figures: 20%, -6.2%, 31,
76, $740m and 9,500 lbs, with a C/R/CL certainty chip on every story.

## How it is built

- `gen.py` draws `entry.png` (1024×1024, Pillow, build time only).
- `main.py` is standard-library only: it copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR` so the grader (stdlib-only, no network) can run it.

## Run

```sh
python3 gen.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
