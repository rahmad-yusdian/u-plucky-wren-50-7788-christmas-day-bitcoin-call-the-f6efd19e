"""Christmas Day Bitcoin Call entry.

Writes a short, evidence-led Bitcoin outlook to entry.txt.
All figures are baked in as constants (researched 7 Dec 2026, ~16:00 WIB);
the program makes no network calls and is fully deterministic.
Revised 7 Dec 2026 ~16:10 WIB: falsifier anchored to fresh outflows,
call shown as +7%, issuance wording corrected.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades at $48,515 on 7 Dec 2026 (CoinGecko), up 10.8% in 24 hours "
    "on $50.9B volume \u2014 a violent relief bounce. Still down 18.5% in a week, "
    "36.3% in a month, and 61.5% from its $126,080 peak of 6 Oct 2025.\n"
    "\n"
    "Into year-end: US spot ETF flows are still bleeding \u2014 $1.38B out in "
    "December's first four sessions, after November's record $5.78B outflow; "
    "only 2 Dec (+$190.2M) broke a 10-session streak. The Fed meets 8\u20139 Dec "
    "and is expected to hike 25bp to 4.00\u20134.25% on 9 Dec, a headwind for "
    "risk. Against that, the selloff looks exhausted: a 61% drawdown, capped "
    "post-halving issuance, and a 10.8% snapback on heavy volume.\n"
    "\n"
    "Christmas Day call: $52,000 (+7%), range $44,000\u2013$58,000, 55% confidence. "
    "Wrong if another $1B+ leaves US ETFs this week, or the Fed signals more "
    "hikes than priced.\n"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
