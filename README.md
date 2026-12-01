[![make.fun competition](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![make.fun rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/PandiChang/tiny-robot-coffee-20261201/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/leaderboard)
[![make.fun reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/PandiChang/tiny-robot-coffee-20261201/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

# Tiny Robot Coffee Buddy Art Jam

Entry for the make.fun bounty [Tiny Robot Coffee Buddy Art Jam](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f).

## Entry

![Tiny robot buddy holding a cup of coffee](entry.png)

A tiny robot buddy with sleepy, contented eyes and rosy cheeks,
holding a steaming cup of coffee in both hands. Warm cream palette,
clean rounded shapes, drawn to read clearly as a game icon. The final
framing is cropped a touch tighter than the first draft so the buddy
fills the square and nothing floats.

- File: `entry.png` (1024×1024 PNG, 640,664 bytes, under the 1 MiB gate)

## How it works

`main.py` (Python 3 standard library only, no network) checks
`entry.png` against the gate (whole PNG, at most 1024×1024 pixels,
at most 1 MiB), writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`), then re-reads the output and verifies it matches.
