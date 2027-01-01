# Change 340 and the install fix (Dec 31, 2026)

## Why the install of 337 to 339 was cut off
- The jobs on GitHub loaded the whole project each time. `ai/predictions` alone is about 1.5 GB of the 1.7 GB, so loading took almost 6 minutes and saving more than 4. The install job may run 10 minutes, so GitHub stopped it while it was saving. Nothing was half installed: the changes stayed in `changes/`.
- The same thing stopped `game-times.yml` (NHL schedule data, cut off in 11 of its last 12 runs) and `sync-watch.yml` (the alert when the sync stops, 8 of its last 12).

## The fix (four workflow files)
- This Mac's GitHub login may not change workflow files, on purpose. So Kuvar uploads these four himself on GitHub (the folder `.github/workflows`, Add file, Upload files). Until that is done the jobs still load everything.
- `install.yml`, `game-times.yml`, `sync-watch.yml` and `push-test.yml` leave out `ai/predictions` when they load the project (`sparse-checkout` on the checkout step). None of these jobs reads that folder. Loading goes from minutes to about 10 seconds.
- `install.yml` may run 20 minutes instead of 10, as a safety net.
- Not changed: `sync.yml`, `live-alerts.yml` and `ai-train.yml`. The AI engine reads the prediction files, so check that first before doing the same there.
- A change file that needs `ai/predictions` would not find it any more in the install job.

## Change 340
- NHL Scoreboard next to Matchup: each team's points and player counts are shown in full. They were cut off below 1300 wide, and on Kuvar's portrait monitor (1080 wide) no number was left at all. The points column has a set width, the team names get the rest.
- From 1300 wide every team name fits too. At 1100 to 1299 only Golden Knights is cut, on the portrait monitor also Blackhawks, Maple Leafs and Blue Jackets (8 names were cut before). Below 1300 the panel's own scroll bar is hidden, because on Windows it would take 17 px from the names; the mouse wheel still scrolls it.
- Every row is 79 px high in every state (before, live, power play, between periods, final), so the list does not jump.
- Between periods, "2nd INT" and its clock go on two lines on narrow screens (`gxSt340`).
- Season graph: the other line is called Opponents instead of this week's opponent.

## How it was tested
- Practice league, hidden Chrome, 1000 to 1536 wide plus portrait, four game states each, with and without a Windows scroll bar; no cut numbers, no overlap, no page errors.
- The four jobs' way of loading was tried on a fresh copy from GitHub: load, install, build and collect, with the same app file as the full copy.
