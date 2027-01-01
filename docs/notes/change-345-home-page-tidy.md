# Change 345: the phone home page in calm cards (Jan 1, 2027)

Live since Jan 1, 2027. Kuvar saw the picture and said "do the new one".

## What is new on the page
- Phone only (up to 640 px wide, `gxUsePhone343()`). The laptop is the same as before (compared pixel for pixel on every main page).
- Six cards with the same spacing, in this order: score, one alert, the box (Today, Win, Graph, Players), Plan to win, The week in numbers, Your team.
- Score card: week picker and arrows on top, both logos, the win chance ring, both scores, one bar, the projected finals and the seven days. A tap on a day shows that day in the box.
- The alert only shows when something needs doing: a player who is out, a goalie who is probably not starting, a goalie who should start, an empty spot. Nothing to do means no card. "Swap" opens Swap players with that player already picked.
- The box has one tab row. Its height slides to fit the side you are on, so there is no empty space under a short side. The first of today's players is at 523 px (before: about 1,080).
- The best pickup is a step of Plan to win (with Simulate and Drop someone else), not a card of its own.
- Your team: 58 px rows with the photo, the name on one line, GP, FPTS and Avg always in view, and every other stat when you slide the table sideways. Nothing was removed.
- Numbers are white only while a game is live in the week on screen.

## Differences from the picture Kuvar approved
- None in the order or the cards. A start time on the hour is written "7 p.m." (not "7:00 p.m.") so it fits beside the name.
- Team names never get smaller than 12 px. A longer name is cut with dots.

## For later changes
- CSS block "change 345" just before `</style>`: `.gx-hm345` is the page, `.gx-tm345` the team card, `.gx-pl345` the plan.
- `GxBox230` holds the phone page (`ph345`). `fit345()` sets the height of the box. It does nothing while the box is grown (double tap, change 254).
- `GxTonight309` has the prop `in345`, `GxPlan332` and `GxBp257` the prop `ph`, `GxStr289` the prop `head`, `GxSwap327` the prop `pill` and the event `gx-sw345` (opens the sheet with a player picked).
- The Win and Players sides are drawn by the same code as before. Only the frame around them is new.

## How it was tested
- Scratch copy, `python3 install.py live` finished, the build and its checks passed.
- Phone at 320, 360, 375, 390, 412, 430 and 640 px: no sideways scroll, nothing sticks out. At 641 px the old layout shows.
- Every button: Swap, the alert, a player in the box, Simulate, Drop someone else, next pickup, League strength, Swap players, a player in the team, the stats picker, sorting by a column, the week arrows. Every pop-up closes on a tap outside and the page is where it was.
- The box: tabs, two quick taps, a finger drag left and right, and an up and down drag that scrolls the page. The turn and the height move smoothly (at most 18 px a frame).
- A live evening, before any game, the last day of a week, a finished week, a later week and another team's matchup. Dark and light look. No page errors.
- Speed on a phone slowed four times: opening the page 208 to 218 ms worst frame (before: 225 to 242), scrolling and turning the same.
