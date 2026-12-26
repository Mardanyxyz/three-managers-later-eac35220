# Three Managers Later

[![make.fun bounty](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/Mardanyxyz/three-managers-later-eac35220/rank.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/Mardanyxyz/three-managers-later-eac35220/reward.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

A one-line excuse for waking up after dozing off in a meeting at work,
built for the make.fun bounty
[The Funniest One-Line Excuse for Falling Asleep in a Meeting](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
($2 in USDC, five paid places).

The idea: closing your eyes to picture the new org chart sounds like
diligence — until the number of managers that changed while you were
out gives the nap away.

## Run

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard-library Python only; writes `entry.txt` (one line, at most
160 characters) into `$OUTPUT_DIR`, defaulting to `/output`.

## License

MIT — see [LICENSE](LICENSE).
