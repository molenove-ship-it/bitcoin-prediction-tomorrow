# Bitcoin Prediction: Price Tomorrow

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/molenove-ship-it/bitcoin-prediction-tomorrow/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/molenove-ship-it/bitcoin-prediction-tomorrow/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A one-line Bitcoin (BTC) price forecast for the close of 6 December 2026 —
the day after entries close — with the market reasoning behind that number,
built for the make.fun bounty **Bitcoin Prediction Price Tomorrow**.

## The call

> Bitcoin closes 6 Dec at $43,800. The $41,541 wick flushed $3.7B of longs, but the rebound stalled at $44,900 with ETF outflows running and Fear & Greed at 9, so thin weekend liquidity grinds price ~$1,100 lower. Wrong if BTC reclaims $47,000 — then the flush was the bottom.

Grounded in the live price at build time (2026-12-05 ~05:40 UTC): BTC ~$44,900
(Binance $44,942 at 05:34 UTC; CoinGecko ~$44,660). Dec 4 crashed from
~$52,853 to a $42,000 low and closed $45,500; Dec 5 wicked to $41,541
before rebounding to ~$44,000–$44,900.

## How it works

`main.py` is fully deterministic: no input, no network, no randomness.
It writes the fixed call to `/output/entry.txt` (the path the grader
reads) and to `entry.txt` next to the script, and refuses to write
anything that would fail the competition gate (UTF-8 text, 1–280
characters, not only whitespace).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
