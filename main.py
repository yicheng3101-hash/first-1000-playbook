"""Write the First $1,000 Playbook entry to /output/entry.txt.

Stdlib only. The entry is one short plan (<=900 chars) for making $1,000
in the first week with an AI agent: a cancellation-fill bot for salons.
"""

import os

ENTRY = (
    "Day 1: pick one leak salons already feel \u2014 a cancelled chair sits empty "
    "while a waitlist waits. Your agent builds a cancellation-fill bot: the moment "
    "a slot opens it texts the waitlist, takes a $20 deposit by link, and rebooks "
    "the chair in under 2 minutes. Day 2: list 60 salons and barbers in one city "
    "with online booking; walk in or DM each owner a demo run on their own phone. "
    "Offer: $250 setup, paid by bank transfer before install, refund if it fills "
    "fewer than 3 chairs in 14 days. Costs: $15 phone number + $10 credits, paid "
    "from the first deposit. Math: 60 pitches \u2192 18 demos \u2192 5 yeses \u00d7 $250 = "
    "$1,250, minus $25 costs = $1,225 in your account by day 7 \u2014 bank transfer "
    "lands same day, $0 fees. Days 3\u20136: install, test 10 fake cancellations, "
    "you approve every text. Only 3 by day 5? Pitch 40 more that evening. "
    "Start today: list 20 salons with a booking page."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 900:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-900")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
