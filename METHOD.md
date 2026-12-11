# Method — One Line for 2027: Bitcoin and AI

Rebuilt 11 Dec 2026 from public data, checked live that day:

- The prediction: by Dec 2027, Turnkey or Fireblocks ships a
  rolling-24h BTC signer cap. Only its human owner can cut the
  cap at once; raises wait 24 hours and the owner can veto them.
  The 50% is the calibrated probability for the two-vendor OR:
  fresh vendor research on 11 Dec 2026 put the honest two-vendor
  chance near 45%, with the asymmetric owner-control combination
  still absent from BTC signers generally available that day.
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
- The scene tests the feature that makes a rolling cap different
  from a per-transaction threshold: cumulative enforcement. At
  3 a.m., an AI makes nine separate $310 sends that fit within
  the rolling 24-hour total. The tenth send would cross that
  total, so the signer blocks it; the entry makes the human cost
  concrete by identifying that tenth send as the rent money.
  This is a mechanism proof, not a claim that nine is a universal
  threshold: the crossing point depends on the owner's chosen cap.
- Field check, 11 Dec 2026: in a fresh census of 1,389 rival
  texts, no rival combined a rolling cap, a named signer vendor,
  instant owner cuts, delayed and vetoable raises, cumulative
  proof through repeated sends, and the $310 scene. The closest
  rivals used a signer cap or signing keys without the full
  asymmetric owner-control mechanism.
