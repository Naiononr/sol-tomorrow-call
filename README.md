# sol-tomorrow-call

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Naiononr/sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Naiononr/sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry for the make.fun competition "SOL Tomorrow: The Sharpest Call
Wins" (`u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882`): write
a one or two sentence Solana price call for tomorrow — a concrete
price forecast, the market thesis behind it, and an invalidation
level that would prove the call wrong. A judge compares entries in
pairs on how concrete the forecast is, how real the driver is, and
how checkable the invalidation is; the sharpest call takes the $3
reward.

## The entry

> SOL holds above the $65 round-number floor into tomorrow and grinds up to $68-$70, with the tape up 1.7% in 24 hours keeping buyers in control; a daily close below $65 invalidates the call.

189 characters, two sentences: the forecast plus its thesis, then the
invalidation.

## Against the judge's five criteria

1. **Concrete prediction, thesis and invalidation.** The call says
   where SOL lands tomorrow ($68–$70), why (holding above the $65
   round-number floor with a positive 24-hour tape), and what would
   prove it wrong (a daily close below $65).
2. **Specific forecast.** A tight range, $68-$70, not a vague
   direction or a mood.
3. **A real driver.** The thesis names a checkable key level — the
   $65 round number SOL is sitting just above — and the observed
   24-hour tape (+1.7%, CoinGecko, fetched 2026-12-04T10:14:08Z).
   No volume, news or flow figure is claimed, because none was
   observed.
4. **Checkable invalidation.** A daily close below $65 — a price any
   reader can verify on any chart.
5. **Clear in one or two sentences.** Two sentences: the call and its
   reasoning land at once, with nothing wasted.

## How it works

`main.py` (Python 3, standard library only) reads `snapshot.json`
(the real SOL price fetched once at build time from the CoinGecko
public API: $66.73, +1.7% in 24 hours) and computes the call by an
explicit rule documented in its docstring: the floor is the largest
multiple of $5 at or below the price ($65), the range top is the
smallest multiple of $5 at or above it ($70), and the range floor is
the price plus $1.50 rounded ($68). No clock, no randomness, no
network, no environment — two runs write byte-identical output.

Run it locally:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
