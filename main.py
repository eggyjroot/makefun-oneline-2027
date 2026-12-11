#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI entry.

Writes one line (at most 200 characters) to /output/entry.txt: an
honest, falsifiable prediction about Bitcoin and AI agents in 2027.
Built from public data checked on 11 Dec 2026 (see METHOD.md): a
rolling-24h BTC spending cap enforced inside the signing key, which
only its human owner can cut instantly while raises wait 24 hours
and can be vetoed — the asymmetric limit pattern whose primitives
are all live (BitGo 48h policy locks, Zodiac delay queues with
owner cancel, Fireblocks deny-before-threshold, Turnkey root
quorum) but whose combination is not GA in any BTC signer yet.
The scene is the Feb 2026 Lobstar Wilde incident ($310 asked,
$441,788 sent, a 1,425x error) restaged honestly as two sends
under the cap: the legitimate $310 goes out, the $441,788 attempt
is blocked whole. Deterministic: the text is fixed in this file,
so every run writes identical bytes.
"""
from pathlib import Path

ENTRY = (
    "60%: by Dec 2027 Turnkey or Fireblocks ships a rolling-24h "
    "BTC signing-key cap only its human owner cuts now; raises "
    "wait 24h, owner can veto; an AI asked $310, sends $310, "
    "tries $441,788: blocked."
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
