# Method — One Line for 2027: Bitcoin and AI

Rebuilt 11 Dec 2026 from public data, checked live that day:

- The prediction: by Dec 2027, Turnkey or Fireblocks ships a
  rolling-24h BTC spending cap enforced inside the signing key
  itself. Only its human owner can cut the cap instantly; raises
  wait 24 hours and the owner can veto them. The 60% is calibrated
  for the OR of the two vendors (vendor research, 11 Dec 2026:
  the 24h + owner-cancel variant puts the OR at ~60-64%).
- The asymmetric pattern (cut now, raise later) is assembled from
  primitives that are all live, but the combination is not GA in
  any BTC signer yet: BitGo locks all policies 48 hours after
  creation (unlock needs support, a second admin, and a Video ID
  call); the Zodiac Delay module queues transactions behind a
  cooldown (docs updated 4 Dec 2026: "one day is a floor, not a
  recommendation") with owner cancel; Fireblocks' Admin Quorum
  lets any admin deny a policy change before threshold; Turnkey's
  root quorum gates policy changes behind human co-approval.
  On-chain BTC script cannot express a rolling velocity cap, so
  the cap has to live in the signer policy engine — exactly where
  Turnkey and Fireblocks sit.
- The scene is the Feb 2026 Lobstar Wilde incident, the only
  real-world case with a complete human-scale number pair: an AI
  agent was asked for ~$310 (4 SOL for a man's tetanus
  treatment) and sent tokens worth $441,788 — a 1,425x error
  (CoinDesk, 23 Feb 2026). The agent was not tricked by an
  attacker; it lost its wallet-state context after a session
  crash, so the entry drops the word "tricked". Restaged under
  the predicted cap as two honest sends: the asked-for $310 goes
  out, the $441,788 attempt is blocked whole. A rolling cap
  rejects the oversized send entirely rather than splitting it.
- Field check, 11 Dec 2026: in a 531-text corpus of this event's
  entries, signer, rolling, Turnkey, Fireblocks, signing key,
  24h, delay, cancel, $310 and 441 all appear 0 times — the
  cap-times-signer cell is empty. The closest rivals use
  per-transaction thresholds, which cannot stop a sequence of
  small sends the way a rolling window can.
