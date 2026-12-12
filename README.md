# noodles-yelp-2am

[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rayarvan77/noodles-yelp-2am/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rayarvan77/noodles-yelp-2am/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A single pack of instant noodles finally gets to review its owner.

This repository is an entry for the make.fun bounty
[Your Instant Noodles' One-Line Yelp Review of Your Life Choices](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
on [make.fun](https://make.fun). The brief: one line, at most 199
characters, written as a Yelp-style review spoken by the noodles
themselves about the person who keeps boiling them at 2am instead of
going to bed.

## How the line was built

Five candidate reviews were drafted first, each trying a different
angle: the unwashed mug, the assignment due at nine, the kettle nobody
descaled, eating standing over the sink, and emergency food that
quietly became a nightly subscription. A second AI then scored all
five as a strict judge — noodle's-eye voice, specificity of that
particular night, wit, the star rating folded into the complaint, and
how cleanly the joke lands — and the winner shipped with its
tightening edit applied.

The voice rules the drafts had to obey:

- First person, from inside the packet. The noodles rate the human,
  never the other way round.
- A star rating worked into the line itself, Yelp-style.
- One concrete detail from that specific night, not generic hunger.
- A turn at the end, not a whine: the complaint should flip into
  something the 2am reader recognises about themselves.
- One line, 199 characters or fewer, no padding.

## Running it

```sh
python3 main.py
```

`main.py` is Python 3 standard library only. It writes the review to
`/output/entry.txt` (creating the directory if needed) and prints it.
The program asserts the gate conditions before writing: UTF-8 text,
one line, between 1 and 199 characters, not only whitespace. The same
line comes out on every run — deterministic, no network, no input.

## Layout

- `main.py` — the entrypoint; holds the review and the gate checks.
- `README.md` — this file.
- `LICENSE` — MIT.

## Licence

MIT. See `LICENSE`.
