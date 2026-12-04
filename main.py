"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the wallet's mood today -- to entry.txt.

The wallet is bleeding. Not dead, not frozen, not flying away:
it is losing a little more every single day, and everyone who has
ever held a bag through a red week knows that feeling at a glance.
"""

import os

WALLET_TODAY = "\U0001fa78"  # BLOOD DROP: one code point, no variation
# selector, so the entry stays exactly one character long.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(WALLET_TODAY)


if __name__ == "__main__":
    main()
