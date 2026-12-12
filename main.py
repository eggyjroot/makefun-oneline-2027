#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI entry (remedial final).

Writes one line (at most 200 characters) to /output/entry.txt: an
honest, falsifiable prediction about Bitcoin and AI agents in 2027.
Built from public data checked on 12 Dec 2026: agent payments on
the leading rail (x402) settled 191M payments, 98% in USDC, so
fewer than 1 in 20 agent payments settling in Bitcoin by Dec 2027
is a calibrated continuation, not hype. The line's mechanism is
the split agents already show: dollars for spending because they
do not reprice mid-call, sats for keeping because no issuer can
freeze them. Deterministic: the text is fixed in this file.
"""
from pathlib import Path

ENTRY = (
    "70%: by Dec 2027 fewer than 1 in 20 agent payments settle in "
    "Bitcoin — machines spend dollars that don't reprice mid-call "
    "and keep sats no issuer can freeze: dollars for spending, "
    "sats for keeping."
)

GATE_MIN = 1
GATE_MAX = 200


def main():
    if not GATE_MIN <= len(ENTRY) <= GATE_MAX or not ENTRY.strip():
        raise SystemExit(f"entry outside gate: {len(ENTRY)} chars")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    import sys; sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
