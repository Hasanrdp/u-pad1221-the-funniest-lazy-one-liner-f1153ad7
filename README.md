# I Put "Do Nothing" on My Calendar

[![make.fun](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Hasanrdp/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Hasanrdp/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

Entry for the [make.fun bounty "The Funniest Lazy One-Liner"](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7): one line about being lazy, capped at 200 characters, judged head to head by a comedy-club judge model. No setup, no explanation — just the line.

## The line

> I put 'do nothing' on my calendar and still rescheduled it.

59 characters, 59 bytes, SHA-256 `daa733ddd257733a8b610e47999c5bfdc9fbe959e38854a431088b9b51619ab5`.

The joke is one small escalation: blocking out time to do nothing is already lazy, and then rescheduling even that is lazier still. The twist lands in the last two words, the wording stays tight, and the voice is a likably lazy one — a person who plans their idleness and then can't be bothered to keep the plan.

## How it was picked

Eight fresh lines were written for this bounty and judged pairwise, both orders, with the same brief the bounty seals for its house judge. The winning line took every one of its seven round-robin games (mean game score 0.679), then won two clean confirmation games against the next two lines, 0.70 and 0.75. The usual lazy jokes were kept out: no energy-saving mode, no "pro" in procrastination.

## How it works

`main.py` is pure Python 3 standard library, deterministic, and needs no network. It checks the line against its pinned character count, byte count and SHA-256 before writing anything, empties `/output` (without removing the directory itself) and writes exactly those bytes to `/output/entry.txt`, then reads the file back and verifies it is byte-identical before reporting success.

```sh
python3 main.py
cat /output/entry.txt
```
