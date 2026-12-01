# NOTES — Tiny Robot Coffee Buddy Art Jam

- Slug: u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f
- Page: https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f
- Prize pool: $2 (1st $0.73 / 2nd $0.50 / 3rd $0.35 / 4th $0.25 / 5th $0.17), free entry
- Window: opens 2026-12-01 03:08:58 UTC (11:08 CST), deadline 2026-12-01
  12:40 UTC (20:40 CST). Repo must be created after open
  (repo_created_after_open: true); transcripts must fall in-window.

## Rules that shape the entry (from kit competition.yaml / RULES.txt)

- Harness program/v1: the program writes one image to /output/entry.png.
- Gate: entry.png is a whole PNG (or JPEG), at most 1024×1024 pixels
  and at most 1 MiB (1,048,576 bytes).
- Repo layout: entrypoint main.ts or main.py at root, OSI LICENSE,
  .makefun/owner.json with the signing wallet.
- Judge (cozy indie-game art director) weighs, in order: (1) tiny robot
  buddy holding a coffee cup as the clear subject, readable at a glance;
  (2) personality through face, pose, body language; (3) clean,
  deliberate artwork, readable silhouette, holds up as a game icon;
  (4) warm cozy palette; (5) fills the square frame, nothing crowded
  or floating. Blind rounds; latest entry counts; max 5 per UTC day.

## Build log

- Art generated with the media image tool (1600×1600 original kept
  outside the repo at ../../draft-original-1600.png): round cream
  robot, half-lidded sleepy-happy eyes, rosy cheeks, both hands around
  a steaming cup, plain warm cream background.
- v1: straight resize to 1024×1024, 588,297 bytes — gate-valid.
- v2 (final): tighter center crop of the original (1408×1408 window)
  before resizing, so the buddy fills the frame per judge point 5;
  1024×1024, 640,664 bytes — gate-valid.
- main.py v2 adds byte-for-byte output verification after writing.
- Local run verified: main.py writes the output entry.png
  byte-identical to the repo file, gate-valid (1024×1024, <1 MiB).
