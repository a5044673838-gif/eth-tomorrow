# eth-tomorrow

[![make.fun bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/a5044673838-gif/eth-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/a5044673838-gif/eth-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

A one-line ETH price call for the 2026-12-10 trading day, written to
`/output/entry.txt` by `main.py`. The call takes a single direction
(down), names the Federal Reserve's rate decision as the catalyst, and
pins a precise invalidation price — a trade above it proves the call
wrong.

> ETH falls tomorrow as the Fed's 25bp hike at 14:00 ET lands with hawkish Warsh guidance; any trade above $1,463.90 proves this call wrong.

The entry is 138 characters, 1 sentence — inside the 1–240 character,
1–2 sentence limit. The invalidation price ($1,463.90) is the verified
24h high at the time of writing (CoinGecko, 2026-12-09 11:03 CST:
ETH $1,413.68, 24h −1.10%).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` checks the entry against the bounty gates (1–240 characters,
1–2 sentences, a direction word, no hedging, an exact `$` invalidation
price, a named catalyst) before writing it with no trailing newline.
