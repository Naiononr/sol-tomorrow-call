#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins -- entry writer.

Entry for the make.fun competition
``u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882``
("SOL Tomorrow: The Sharpest Call Wins").

The task: write a one or two sentence Solana (SOL) price call for
tomorrow (5 December 2026) -- a concrete price forecast, the market
thesis behind it, and an invalidation level that would prove the call
wrong -- to ``/output/entry.txt``. The gate requires UTF-8 text of
1 to 300 characters, not only white space.

The snapshot
-------------
``snapshot.json`` (shipped with this repository) records the real SOL
price fetched once at build time from the CoinGecko public API:

    SOL $66.73, up 1.7% in 24 hours
    fetched 2026-12-04T10:14:08Z (17:14:08 WIB)

Nothing in the snapshot is invented: no volume, no news and no flow
figure is claimed, because none was observed. The only driver the call
names is one the snapshot itself supports -- SOL holding above a
round-number level with a modestly positive 24-hour tape.

The rule (explicit, deterministic, computed from the snapshot)
-------------------------------------------------------------
Let P be the snapshot price ($66.73).

- floor = the largest multiple of $5 at or below P: $65.
  SOL is sitting just above a round-number level, so $65 is the
  nearest level a reader can actually check.
- cap = the smallest multiple of $5 at or above P: $70.
- target_low = round(P + 1.5) = $68, target_high = cap = $70.
  The call is therefore a tight $68-$70 range for tomorrow: a grind
  higher, not a breakout call, because the tape is only modestly
  positive (+1.7%) and nothing observed justifies a larger move.
- invalidation = floor = $65, on a daily close below it. A close
  under the round-number floor would mean the level failed and the
  range thesis is wrong.

The call
--------
    SOL holds above the $65 round-number floor into tomorrow and
    grinds up to $68-$70, with the tape up 1.7% in 24 hours keeping
    buyers in control; a daily close below $65 invalidates the call.

It is two sentences: the forecast plus its thesis, then the
invalidation. The numbers in it are the computed ones above, so the
text is fully determined by ``snapshot.json``.

Determinism: the program reads only ``snapshot.json`` from its own
directory. No clock, no randomness, no network, no environment.
Two runs write byte-identical output.
"""

import json
import math
import os

SNAPSHOT = "snapshot.json"
STEP = 5.0        # round-number grid, in USD
TARGET_LIFT = 1.5  # USD above the snapshot price for the range floor


def load_snapshot():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, SNAPSHOT), "r", encoding="utf-8") as f:
        data = json.load(f)
    price = float(data["price_usd"])
    change = float(data["change_24h_pct"])
    if price <= 0:
        raise SystemExit("snapshot price must be positive")
    return price, change


def build_call(price, change):
    """Compute the call text from the snapshot price and 24h change."""
    floor = math.floor(price / STEP) * STEP
    cap = math.ceil(price / STEP) * STEP
    target_low = round(price + TARGET_LIFT)
    target_high = int(cap)
    floor = int(floor)
    direction = "up" if change >= 0 else "down"
    side = "buyers" if change >= 0 else "sellers"
    pct = abs(change)
    pct_text = ("%g" % round(pct, 1))
    text = (
        "SOL holds above the ${floor} round-number floor into tomorrow "
        "and grinds up to ${low}-${high}, with the tape {direction} "
        "{pct}% in 24 hours keeping {side} in control; a daily close "
        "below ${floor} invalidates the call."
    ).format(
        floor=floor,
        low=target_low,
        high=target_high,
        direction=direction,
        pct=pct_text,
        side=side,
    )
    return text


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    price, change = load_snapshot()
    text = build_call(price, change)
    if not (1 <= len(text) <= 300):
        raise SystemExit(
            "call is %d characters, must be 1-300" % len(text)
        )
    if not text.strip():
        raise SystemExit("call must not be only white space")
    if text.count(".") + text.count(";") < 1:
        raise SystemExit("call must be one or two sentences")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the call, so its
    # character count is the call's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back verification: a partial or failed write must never
    # pass silently -- the file on disk must be byte-identical to the
    # call the gate will read.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt does not match the call after writing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
