# Change 342: the AI's old prediction files are packed (Jan 1, 2027)

## What was wrong
- `ai/predictions` held 1,471 MB of plain text, out of 1,596 MB for the whole project. Every job on GitHub loads the whole project first, which took more than 5 minutes.
- **The website fell behind during games.** Publishing took about 6 minutes (306 of 324 seconds were loading), and every new save cancels the publishing that is still running. From Dec 31 to Jan 1 only 92 of 300 runs finished. The longest wait for new numbers was 101 minutes, in the afternoon games of Dec 31.
- **The sync had a hole of up to 20 minutes every hour**, because each new run loads the project first.
- Installs, `game-times.yml` and `sync-watch.yml` were cut off at their time limits for the same reason.

## What it does
- `ai_engine.py` packs the days that are over: `2026-12-30.jsonl` becomes `2026-12-30.jsonl.xz`. These files repeat themselves so much that they get about 50 times smaller: 1,471 MB becomes 30 MB.
- Nothing is lost. Each packed file is read back and compared before the plain one is removed. Today and tomorrow stay plain, because rows are still added to them.
- It is the last step of a round, after everything else is saved, for at most 90 seconds and only when the round is not slow already (the sync stops the script after 300 seconds).
- `read_rows`, `pred_days` and `learn_gs_df` in `gm_combo.py` read both kinds. Use `pred_days(root)` for the list of days, not the file names.

## How it was tested
- The engine's own tests, with 4 new ones (42 of 42 pass).
- On a copy of all 90 real files: every packed file is the same as the original when unpacked, the whole AI report from 1,894,099 rows is the same, and the goalie-start learning reads the same 231,316 rows.
- One whole round with the first packing took 65 seconds.
- The project loads in 5 seconds instead of 17 on this Mac. How fast it gets on GitHub is only known once it is live.

## If this change is ever taken back
- The old code does not see packed days. Unpack each `.jsonl.xz` in `ai/predictions` to its `.jsonl` first (Python: `lzma.open`).
