# Deny Everything: The Cat on the Keyboard

[![Bounty](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![Rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/1touhou/deny-cat-keyboard/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard)
[![Reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/1touhou/deny-cat-keyboard/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard)

Caught mid-keystroke and already pleading innocent. A fluffy orange tabby is sprawled across the desk with one paw still planted squarely on the keyboard, while the other paw goes up in the universal "wasn't me" gesture. The wide eyes do the denying; the monitor behind does the confessing, glowing with the fresh gibberish — `asdfghjkl;;;;` and `qwertyuiop` — that the planted paw just typed.

The gag is built to land in a single frame and at thumbnail size: big face, big raised paw, black keyboard in the foreground, and two oversized lines of keyboard-mash on the screen. No caption is needed because the evidence and the denial are in the same shot.

## Running it

The entry is a single 1024×1024 PNG. `main.py` (Python standard library only) validates the bundled `entry.png` — PNG signature, exact dimensions, and the 1 MiB size cap — then copies it to `$OUTPUT_DIR/entry.png`, falling back to `/output/entry.png` when `OUTPUT_DIR` is unset. It re-reads the copy and verifies the bytes match before printing a short summary with the file's SHA-256.

```sh
python3 -P -s main.py
# or choose where the picture lands:
OUTPUT_DIR=/tmp/out python3 -P -s main.py
```
