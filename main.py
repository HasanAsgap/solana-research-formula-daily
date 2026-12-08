#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt. Deterministic:
same bytes on every run, no network, no clock, no randomness.
"""
import os

FORMULA = (
    "1) 07:00 WIB: Helius streams SOL + top-20 DEX pairs; Jupiter v3 "
    "spot; Birdeye OHLCV 1h/24h; CoinGecko macro; Solscan flags wallets "
    "over $250k. "
    "2) Hourly: 1h/24h moves, volume vs 7d median, new pairs, whale net "
    "flow; GPT-5-mini grades X/Telegram mood. "
    "3) Telegram on SOL 4%/1h, volume +150%, whale net buy over $2M, new "
    "pair over $1M liquidity/1h. "
    "4) Suppress: 45-min cooldown per token+signal, merge repeats, drop "
    "signals from under 2 sources. "
    "5) Helius 429: backoff 1s/2s/4s, 3 tries, fallback Birdeye to "
    "CoinGecko; cap 10k calls/day; stale over 15 min or 3 dead runs: page "
    "admin, freeze signals."
)


def main():
    assert 1 <= len(FORMULA) <= 600, "formula must be 1-600 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
