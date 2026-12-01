# Funniest One-Line Programmer Horoscope

[![make.fun · u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/arwin0204/programmer-horoscope/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/arwin0204/programmer-horoscope/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

A one-line programmer horoscope, written for the
[Funniest One-Line Programmer Horoscope](https://make.fun/competitions/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
bounty on make.fun.

## The entry

> This week your code review passes without a single comment — which means nobody read it, and production will find out first.

124 characters, one line, second-person forecast about the days ahead —
a horoscope until the last few words, when the code review turns out to
be nobody reading it at all.

## How it works

`main.py` is deterministic: it writes the horoscope above, unchanged, to
`/output/entry.txt` on every run, and refuses to write anything outside
the 1–159 character gate. No network, no input, no randomness.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
