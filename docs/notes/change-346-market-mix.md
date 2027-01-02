# Change 346 (Jan 1, 2027): today's expected points mix market lines with the app's own model

**What it does.** For today's games, a forward's or defenceman's expected points are 70% market lines and 30% the app's own model, worked out stat by stat (goals, assists, shots, power play points, blocks). Plus/minus, hits and shorthanded points have no line, so those stay the app's own. Goalies, later days, season averages and trades are as before. The player screen has a new card, "Expected today", that shows each stat, its points, and what the app alone would have said.

**Rules for the screen.** Only expected points are shown. No prices, no company names, no links.

**Files.**
- `gm_market.py` (new) is called by `ai_engine.run()` on every sync. It reads the free ESPN feed, only for games that have not started: each game about every 28 minutes, and on every sync in the last 80 minutes. It writes `expected-today.json` (today and yesterday, about 30 KB).
- `ai_engine.py`: the saved "combo" prediction of a skater is the mix when there is one, so day history and the accuracy report grade what the app really showed. `gm_combo.py` still learns only from the espn, gm and ai numbers, so the mix cannot feed back into it.
- `fantasy-gm.html`: `gxMix346(p, dt)` is the one place that reads the mix, and `gxCombo124(p, K, dt)` returns it. Every screen goes through there, so the number is the same everywhere. `gxCombo124(p, K, dt, true)` gives the app's own number. The small live nudges on the Matchup page are not applied on top of the mix (tested, no gain).

**When it shows.** The lines come out on game day. Before that, or if the feed is down, the app shows its own number, exactly as before. A game's numbers are locked when the puck drops. If one player's lines are pulled he goes back to the app's own number; if a whole game's lines are pulled the last ones are kept.

**What the test said** (17,767 skater games, Oct to Dec 2026, each month predicted from the other months):
- Average miss: app 4.24, lines alone 4.26, mix 4.24. So on an ordinary night it is about the same.
- The squared miss, which punishes big misses, is lower by 0.29 (noise 0.04), and lower in all three months.
- Where the app and the lines were a point or more apart, the mix landed closer to what happened than the app did.

**To turn it off:** make `gxMix346` return null in the app, and take the `gm_market.run` call out of `ai_engine.py`. Everything then works as before 346.

**To tune it again:** the numbers in `FIT` turn a line into an expected count. Work them out again from a new stretch of games before changing `SHARE`.
