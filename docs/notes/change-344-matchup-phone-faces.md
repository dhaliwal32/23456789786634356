# Change 344: faces and roomier rows on the phone Matchup page (Jan 1, 2027)

Live since Jan 1, 2027. Kuvar picked "Faces, full stats, roomy" and then said "i like the new matchup" to the picture.

## What is new on the page
- Phone only (360 to 640 px wide). Every player has his photo (30 px) at the outer edge of his side, with the team badge on the photo. The small team logo beside the name is gone, because the badge says the same thing.
- Line 1 is the photo and the name, line 2 the game ("@NSH 4-5 SO Final"), line 3 the stat line. Lines 2 and 3 start under the photo, so the game line keeps the full width it had and the stat line also runs under the score. Nothing in them is cut at 375 px and wider.
- A stat never splits over two lines ("2 SOG" stays together).
- Every row has one height: 94 to 96 px once a game has started (it was 80 to 84 and uneven), 64 to 66 px before any game has started (it was 56 to 58).
- The goalie "may sit" dot is on the corner of the photo.
- The week view (Summary) has the same rows. "dropped" moved from beside the name to the line under it.
- Laptop: the picture is the same pixel for pixel. Phones under 360 px wide keep the old rows, there is no room for a photo beside the name.

## Differences from the picture Kuvar approved
- The picture had no opponent in the game line (the test data had no games for that day). With the real text the line was cut beside the photo ("@NSH ..."), so it moved under the photo.
- Because of that the rows are about 95 px, not 88, and the page is 12% longer than before (2,879 against 2,570 px), not 7%.
- Names still cut with three dots at 390 px: R. Nugent-Hopkins and S. Gostisbehere (before: R. Nugent-Hopkins and S. Wedgewood). At 360 px it is 5 names, before 3.

## For later changes
- It is almost all CSS: the block "change 344" just before `</style>`, written once in the change file for the day rows (`.gx-dr106`) and the week rows (`.gx-ws209`). The heading row (`.gx-tt147`) is left out on purpose.
- `.gx-pc` must stay a real box (it opens the game pop-up on a tap). Only the div inside it has `display: contents`.
- The 30 px photo is an exception to change 223 (34 px in phone lists), to leave room for the name.
- `gxNb344()` keeps each stat together. The photo dot is `data-gx="344d"`, the "dropped" tag under the name is `.gx-dp344`; both are hidden on the laptop.

## How it was tested
- Scratch copy, `python3 install.py live` finished, Babel 7 build, the three build checks passed. The same tests were run again on the files that are live.
- Phone at 320, 359, 360, 375, 390, 393, 412, 430 and 640 px wide: no sideways scroll, nothing sticks out, nothing overlaps.
- A live day, a finished day (11 stat lines, none cut, the two sides never touch), the next day (no game started) and the week view.
- Tap a side: the game pop-up opens, a tap outside closes it, the page is where it was. Tap a name: the player screen opens and closes the same way.
- Dark and light look. No page errors (one missing team logo in the test data, the same before the change).
- Speed on a phone slowed four times (one run each): scrolling is the same (worst frame 16 to 28 ms). Opening the page is a little slower, worst frame 90 to 120 ms against 78 to 82, because it now draws 46 photos.
