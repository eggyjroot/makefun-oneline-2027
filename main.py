#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI entry.

Writes one line (at most 200 characters) to /output/entry.txt: an
honest, falsifiable prediction about Bitcoin and AI agents in 2027.
Built from public data checked on 11 Dec 2026 (see METHOD.md): a
rolling-24h BTC signer cap enforced by the signing service. The
human owner can cut the cap at once, while any raise waits 24
hours and can be vetoed. Because the cap is cumulative across the
rolling window, repeated small sends cannot evade it one by one:
in the entry's 3 a.m. scene, nine $310 sends fit under the cap,
and the tenth send — the rent money — crosses the rolling total
and is blocked. The 50% probability is the calibrated chance that
Turnkey or Fireblocks ships this owner-controlled combination by
Dec 2027. Deterministic: the text is fixed in this file, so every
run writes identical bytes.
"""
from pathlib import Path

ENTRY = (
    "50%: by Dec 2027 Turnkey or Fireblocks ships a rolling-24h "
    "BTC signer cap only its human owner cuts at once; raises "
    "wait 24h, owner vetoes; 3 a.m. AI sends $310 nine times; "
    "tenth, rent money: blocked."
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
