# The Daily Solana Research Formula

[![Bounty](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/HasanAsgap/solana-research-formula-daily/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/HasanAsgap/solana-research-formula-daily/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research
and alerting — 597 characters, five ordered steps, named sources (Helius,
Jupiter, Birdeye, CoinGecko, Solscan), real thresholds, Telegram alerting
with suppression, and fail-safe handling for rate limits, cost, missing
data and retries.

`main.py` writes the formula deterministically to `/output/entry.txt`
(no network, no clock, no randomness; byte-identical on every run).
