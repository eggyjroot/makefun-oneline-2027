#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI entry.

Writes one line (at most 200 characters) to /output/entry.txt: an
honest, falsifiable prediction about Bitcoin and AI agents in 2027.
Built from public data checked on 10 Dec 2026 (see METHOD.md):
agent payment rails settle ~99% in dollar stablecoins while real
agent spend is still tiny, and the agent credit layer is only now
being built. Deterministic: the text is fixed in this file, so every
run writes identical bytes.
"""
from pathlib import Path

ENTRY = (
    "65% call: by Dec 2027 AI agents will borrow more working "
    "capital against BTC collateral than they ever spend in BTC "
    "— stablecoins are their cash, Bitcoin is their credit line."
)

GATE_MIN = 1
GATE_MAX = 200


def main():
    # The sealed scorer accepts UTF-8 text of 1 to 200 characters that
    # is not only whitespace; refuse anything outside the gate so a
    # future edit of ENTRY cannot silently produce an invalid entry.
    if not GATE_MIN <= len(ENTRY) <= GATE_MAX or not ENTRY.strip():
        raise SystemExit(f"entry outside gate: {len(ENTRY)} chars")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
