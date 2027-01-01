# Change 343: the phone Players page is a list that fits (Jan 1, 2027)

Live since Jan 1, 2027. Kuvar picked it from the look-and-feel plan ("Players list: yes, build it now").

## What is new on the page
- Phone only (640 px and less), Free agents view: the sideways table is now a short list. Each row has the rank, the photo, the name and position, then "TEAM, games, points a game", and on the right the points he adds ("points added", the same number as the Adds column).
- On top of the list: All / F / D / G (the same filter as in Filters, both stay in step) and a List / Table switch. Table brings the old table back with every stat. The choice is remembered on the device (`gxPk217.vw343`).
- Rows are 60 px, names cut with three dots if they are too long, numbers are plain white, no green or red.
- The laptop table is unchanged (its page code is the same before and after, compared in the test).
- All players, Injured and Watchlist still use their tables on the phone. They are other parts of the page and were not in the picture Kuvar approved.

## For later changes
- `gxUsePhone343()` is true at phone width and follows the screen when it is turned. `GxPkTop343` is the top row, `GxPkList343` the list. In `Pickups`, `lst343` is true when the list is on show.
- While the list is on show the page skips the Win column sums and the last-five read, because the list does not show them. That is why it is faster. If a later change shows Win or Last 5 in the list, take `lst343` out of `wins`, `wAll79` and `ids` again.
- The list is always sorted by points added. The sort headings only exist in the table.

## How it was tested
- Scratch copy, `python3 install.py live` finished, Babel 7 build, the three build checks passed.
- Phone at 320, 360, 375, 390, 430 and 640 px wide: nothing sticks out, every row 60 px, no sideways scroll. At 641 px and on the laptop the table shows as before.
- Buttons: All, F, D, G, List, Table, search, "no match" text, more rows on scroll (40, 80, 120).
- Tap a row: the player screen opens. Close with the X, with a tap outside, or Back: the list is where it was (same scroll place). Simulate from the player screen opens and closes as before.
- Dark and light look. No page errors (one missing team logo in the test data, the same before the change).
- Speed on a phone slowed four times: first scroll worst frame 123 ms before, 68 ms after; long freezes 486 ms before, none after; the page has half as many parts (772 instead of 1,534).
