# The Funniest Lazy One-Liner

One line about being lazy, capped at 200 characters, judged head to head
by a model with a comic's ear. This entry's line:

> I put 'do nothing' on my calendar and still rescheduled it.

The line is 59 characters (59 bytes, no trailing newline). The program
`main.py` writes exactly that text to `/output/entry.txt` and verifies
its byte count and sha256 against the pinned values before reporting
success, so the output is deterministic on every run.

[![make.fun](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Hasanrdp/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Hasanrdp/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

## How to run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
Standard library only; no dependencies.

## License

MIT — see `LICENSE`.
