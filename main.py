#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI entry.

Writes one line (at most 200 characters) to /output/entry.txt: an
honest, falsifiable prediction about Bitcoin and AI agents in 2027.
Built from public data checked on 10 Dec 2026 (see METHOD.md):
crypto-backed lending is $67B growing 49%/yr, agent credit pools
are live on-chain for ID-registered agents, and real agent spend
is still tiny — so Bitcoin reaches agents as credit before cash. Deterministic: the text is fixed in this file, so every
run writes identical bytes.
"""
from pathlib import Path

ENTRY = (
    "65%: by Dec 2027 agents with on-chain IDs will borrow $50M+ "
    "against BTC collateral while spending under $5M in BTC "
    "— Bitcoin becomes their credit line before it becomes their cash."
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
