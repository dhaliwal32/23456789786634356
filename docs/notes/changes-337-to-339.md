# Changes 337 to 339 (written Dec 31, 2026)

These rows are not yet in the change log of `docs/how-to-make-a-change.md`. Written on the branch `work/bottom-bar-and-sides`; they go live only when Kuvar says so.

| 337 | Phone (640 px and less): the page itself never scrolls any more, only `.gx-scr337` inside the frame `.gx-ap337` does, so the menu and the NHL Scores bar cannot drift up the screen (Kuvar's picture of Dec 31: the bar stood in the middle of the Matchup page). Laptop scrolls the page as before. The lock behind pop-ups (149) now only stops the scroller on phones (`lk337`). Back and Forward return to the same spot on the page. Left out on purpose: tapping the very top edge of the iPhone may no longer jump to the top (Kuvar said fine); tapping the tab you are on still does |
| 338 | The box on the Roster page puts the teams on ESPN's sides, like Matchup (316): away left or on top, home right or below. Names, scores, share bar, projected line, small numbers, day tiles, Day and Players columns, Graph and the matchup list all follow. Your own numbers stay the bold ones. Also fixed: after picking another matchup or week the last score stayed up to 20 seconds |
| 339 | The NHL stopped sending the app its skater, goalie and team tables (`api.nhle.com/stats/rest`): only 100 players a day from Nov 19, "Unsupported request" since Dec 17. So grading, the nightly AI history, the GM model and the signals (form, ice time, luck, goalie starts) ran on old or cut-off numbers. New file `nhl_games.py` reads each finished game from the NHL's open game pages and builds the same tables from saved games. The damaged days (Nov 17 to Dec 16) are read again by themselves, a few per sync. Setup has a new source "player stats": not working when 2 or more game days of the last two weeks have no good results |

## For later changes

- Phone scrolling: use `gxY337()` to read the place and `gxTo337(y)` to move, never `window.scrollY` or `window.scrollTo`. An `IntersectionObserver` in the page needs `root: gxScr337()`. New pop-ups still only need their class in `SEL` (149).
- Sides in the Roster box: `gxFlip338(w, me, opp)` is true when the team the box is about is at home (goes on the right).
- Season tables: `nhl_games.stats(kind, season, start, end)` gives the old field names. Do not go back to the NHL's own tables. The shift lists that `gm_onice.py` reads at that address still work.
- A graded day keeps `at` (when each game was read) in `ai/labels/<day>.json`, and `src: "web"` in the label state. A day with exactly 100 skaters and no `at` is one of the damaged ones and is never trusted.
- Checks that need no internet: `python3 nhl_games.py --selftest` and `python3 ai_engine.py --selftest`.
- After these go live: grading catches up within the first few syncs (Setup may say "player stats not working" until then), and the AI's history that night.
- Not done, needs Kuvar's OK: `ai/predictions` is about 1.5 GB, and some days made from the cut-off numbers are up to 93 MB (GitHub refuses files over 100 MB).
