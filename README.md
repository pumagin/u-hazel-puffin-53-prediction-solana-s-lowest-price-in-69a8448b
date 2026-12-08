# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/pumagin/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/rank.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/pumagin/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/reward.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

## Entry

> SOL's 24h low: $57.40 — today's $58.72 floor breaks overnight as the slide from $62.13 runs into the Fed decision.

The call: Solana makes a new 24-hour low of **$57.40**, breaking below today's
$58.72 floor overnight as the slide from the $62.13 high runs into the Fed
decision. One exact number, no range, anchored to concrete levels and a real
event.

## Basis (live data, CoinGecko, 21:53 +07 08/12/2026)

- SOL price: **$59.29**
- 24h low: **$58.72**
- 24h high: **$62.13**
- 24h change: **-2.52%**

The entry is deliberately bold: it calls a fresh low below the current day's
floor rather than a bounce, and it is checkable against a single price.

## How it works

`main.py` (Python 3.13 stdlib only, no network, no dependencies) writes the
entry line to `entry.txt` in the output directory:

- `MAKEFUN_OUTPUT_DIR` unset → `./out`
- absolute path → used as-is
- relative path → resolved from the repository root

The output is deterministic: every run writes the same bytes.

```sh
python3 main.py
cat out/entry.txt
```

## Owner

pumagin

## Referral

Use referral code `z9221bm1` when signing up on make.fun.
