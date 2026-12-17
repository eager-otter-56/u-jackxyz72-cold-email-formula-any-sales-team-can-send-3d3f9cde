[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/eager-otter-56/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/eager-otter-56/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

# Cold Email Formula Any Sales Team Can Send

A reusable, copy-paste cold email formula in one entry: three
subject-line variants, a personalized opener template, one clear
low-friction call to action, and a short follow-up message.
Swap the bracketed placeholders — `[FirstName]`, `[Company]`,
`[Award/Milestone]`, `[Pain point]`, `[Product]` — for each prospect.

## Run

```sh
python3 -P -s main.py --output /output
```

Writes the entry text (513 characters, within the 1,000-character
gate) to `/output/entry.txt`, then reads it back and verifies it
byte-for-byte before exiting 0.

Output location, in precedence order:

1. `--output <dir>` — or `--output <path>.txt` to name the file itself
2. `$MAKEFUN_OUTPUT_DIR` (when `--output` is not given)
3. `/output` (default)

`--input` is accepted for harness compatibility and ignored.
The output directory is created if missing and never removed;
the file is written via a temporary sibling and atomically replaced,
so a failed write cannot leave a truncated `entry.txt`.
Exit code is non-zero (with a message on stderr) if the entry fails
its self-check (length, surrounding whitespace, required sections)
or the output cannot be written/verified.

Python 3 standard library only; no network, secrets, or files read
outside this repository.
