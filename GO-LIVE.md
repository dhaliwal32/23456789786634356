# Put everything live

## [Open the merge page](https://github.com/dhaliwal32/23456789786634356/compare/main...work/live-now?expand=1)

1. Press **Create pull request**.
2. Press **Merge pull request**, then **Confirm merge**.

That is all. Everything is already built and tested, so nothing else has to run. About 15 minutes later, close the app and open it again.

## What this adds

- 337: on the phone the top menu and the NHL Scores bar stay where they are
- 338: the Roster page has the teams on the same sides as Matchup and ESPN
- 339: player stats come from the NHL's open game pages again, and the damaged days since November 17 are read again
- 340: points in the NHL Scoreboard are never cut off on the laptop and the big monitor
- 341: Plan to win lists every move you have left this week, each on its best day
- 342: old AI files are packed about 50 times smaller with nothing lost, so the website is updated faster during games

To take it all back: Actions, Install changes, Run workflow, mode **undo**.

## For Claude on the PC

Only when Kuvar asks you himself to put Fantasy Islands live. Join the branch `work/live-now` into `main` with a normal merge and add nothing to it. On GitHub itself that is one call, without loading the 1.6 GB project:

```
gh api -X POST repos/dhaliwal32/23456789786634356/merges -f base=main -f head=work/live-now
```

It is one commit: exactly what `python install.py live` and `node build_app.js` make from the changes 337 to 342, with the undo copy. It touches no file that the syncs write and no job file. The old install job starts by itself afterwards and finds nothing waiting, which is fine. Then check that the website shows the new `build/app.js`.
