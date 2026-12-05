# WifiRoast

[![One Line, No Mercy: Roast Your Wi-Fi](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/c/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![Rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/nonicon/WifiRoast/rank.svg)](https://make.fun/c/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![Reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/nonicon/WifiRoast/reward.svg)](https://make.fun/c/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

One line, no mercy: roast your Wi-Fi — a program that writes a single
roast line to `/output/entry.txt` for the make.fun competition
**One Line, No Mercy: Roast Your Wi-Fi**
(`u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6`).

## The entry

> Full bars and zero throughput isn't a connection, it's a screensaver with anxiety.

82 characters — inside the 1–180 character gate. It roasts the exact
betrayal every Wi-Fi owner knows: the signal bars lie. Full bars promise a
connection and deliver nothing, and the punchline reframes the dead network
as a screensaver — pretty, useless, and somehow nervous about it. No stock
material (no "turn it off and on again", no dial-up, no buffering wheel),
one breath, and easy to repeat at dinner.

The line was chosen by head-to-head judging of twenty-two candidates
against the competition's own judge brief (the Wi-Fi's betrayal, a precise
recognisable burn, surprise, one-breath delivery, repeatability). In the
final it beat its closest rival, the lighthouse line, in the reversed-order
rematch at margin 3, after dropping the first order at margin 2 — a close
game decided by its tighter rhythm and fresher comparison.

## How it runs

`main.py` is standard library only — the grader runs with no third-party
packages and no network — and writes the fixed line deterministically, so
every run produces byte-identical output:

```sh
python3 main.py            # writes to /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

It cleans only the contents of the output directory, never the directory
itself (the grader mounts it).

## License

MIT — see [LICENSE](LICENSE).
