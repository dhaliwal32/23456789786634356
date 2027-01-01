# Change 341: the whole week's plan (Dec 31, 2026)

## What is new on the page
- Plan to win lists every move left this week, not only the best pickup: up to two rows under the card, each with the day, who to add, who to drop, the points it adds and the win chance after it. Tap a row for the player.
- The rows follow the pickup and the drop that are on show in the card. They slide open and closed, and the number of rows is remembered, so nothing jumps while the page loads.
- When no move is left, or after the first game of the week's last day, the card shows the best pickup for next week, at the end of the list. The Pickups page says so too ("showing next week") instead of showing an empty list.
- A sync no longer blanks the card, sends him back to the first option, or forgets which drop he chose.

## What was wrong in the maths
- **Tonight's game was left out of the win chance** of a pickup made before puck drop. A planned pickup is not on ESPN's list for today, so the app treated him as sitting. `onEspnDay` now lets a planned pickup count from his first day.
- **Goalies counted 30% too much in Pickups.** An old default (`gw` 1.3) was still used although its setting is gone from the page. Over 1,094 starts this season goalies scored 4% under their projection, so there was no reason for it.
- **A goalie with a confirmed start could be missed**: the first look used his season share of starts. It now uses the start chance of each day.
- **Only free agents who can take the place of somebody he may drop** are looked at. With one goalie free to drop, the first 40 were all skaters and nothing was found.
- **`buildPlan` is new.** It looked at the 45 free agents with the most points, so a goalie with one game could be missed. It now goes through all of them, best first, and stops when nobody further down can beat the best move. The position minimums hold on every day left, not only on the day of the move.

## How it was tested
- Practice league, hidden Chrome. Every row of 600 plans was worked out again with separate maths (zero, one, two and three players free to drop): points, win chance, days and position minimums all agree.
- For 16 situations every possible move (up to 4,800) was tried: the plan picked the best one each time.
- Height measured frame by frame on phone and laptop while loading, flipping, syncing and choosing another drop: never moved.
- On a phone four times slower than this Mac the plan adds about 0.1 second, after the slide of the card.

## Tried and left out
- A hint "better if you wait a day": it never applied in more than 100 pickups.
- Extra weight for the top power play, for rising ice time or for a hot week, and goalie sit or start by win chance: none of them beat the projection on this season's games.

## Not known
- Whether ESPN takes a pickup made late on Sunday night from the old or the new week's moves. No official page says it, so the app makes no claim.
