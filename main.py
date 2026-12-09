"""ETH Tomorrow: Sharpest Price Call Wins (make.fun bounty).

Entry: one sharp call on where ETH goes on the 2026-12-10 trading day.

Price verification (done by the builder before drafting):
  - 2026-12-09 11:03 CST, CoinGecko simple price API
    (api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd
    &include_24hr_change=true): ETH $1,413.68, 24h change -1.10%.
  - Parent-task baseline, same morning ~10:35 CST: about $1,424.8,
    24h high $1,463.90, 24h low $1,407.66.
  - The invalidation price below ($1,463.90) is the verified 24h high:
    a trade above it means the market rejected the bearish call.

Catalyst (verified): the Federal Reserve announces its rate decision on
Dec 9 at 14:00 ET (Dec 10, 03:00 Beijing time), squarely inside
tomorrow's trading window. The market has almost fully priced a 25bp
hike to 4.00-4.25%; Chair Warsh's press conference follows. A hike
delivered with hawkish guidance is the day's main ETH driver, and the
decision, the hike size, and the press-conference tone are all checkable
after the fact.
"""

import os
import re
import stat

ENTRY = (
    "ETH falls tomorrow as the Fed's 25bp hike at 14:00 ET lands with "
    "hawkish Warsh guidance; any trade above $1,463.90 proves this "
    "call wrong."
)

DIRECTION_WORDS = ("falls", "slides lower", "drops", "rises", "climbs", "rallies")
HEDGE_WORDS = ("maybe", "might", "could", "possibly", " or ", "either")
INVALIDATION_RE = re.compile(r"\$[0-9]{1,3}(?:,[0-9]{3})*\.[0-9]{2}")


def sentence_count(text):
    # A sentence ends on . ! ? followed by whitespace or end of string,
    # so the decimal point in $1,463.90 does not count as a boundary.
    return len(re.findall(r"[.!?](?=\s|$)", text))


def validate(entry):
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not 1 <= len(entry) <= 240:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-240")
    sentences = sentence_count(entry)
    if not 1 <= sentences <= 2:
        raise ValueError(f"entry has {sentences} sentences, must be 1-2")
    lowered = entry.lower()
    if not any(word in lowered for word in DIRECTION_WORDS):
        raise ValueError("entry has no direction word")
    if any(word in lowered for word in HEDGE_WORDS):
        raise ValueError("entry hedges or bets both ways")
    if not INVALIDATION_RE.search(entry):
        raise ValueError("entry has no exact $ invalidation price")
    if "fed" not in lowered and "fomc" not in lowered:
        raise ValueError("entry names no catalyst")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars, "
          f"{sentence_count(ENTRY)} sentence(s))")


if __name__ == "__main__":
    main()
