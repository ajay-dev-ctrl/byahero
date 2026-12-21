# byaHERO UI screens: how to open them in Figma

1. Open Figma and create a new design file.
2. Drag `svg/00_BiyaHero_full_board.svg` onto the canvas to get every screen at once. To bring in a single screen, drag any other file from `svg/` instead.
3. Each screen arrives as a group. Select a screen and press **Ctrl+Alt+G** ("Frame selection") to turn it into a Frame you can prototype with.
4. Every text line is real, editable text, and every shape is its own layer, with layer names like `Button / Request tricycle`.
5. The screens use the **Inter** font, which Figma already has.

## Screens

| Role | Screens |
|---|---|
| Commuter app | C1 Sign in, C2 Home, C3 Fare and ride type, C4 Fare negotiation, C5 Ride in progress, C6 Assist chatbot, C7 Trip history |
| Sari-sari store terminal | S1 Book for a walk-in commuter, S2 Store trip log (offline queue) |
| Driver (keypad phone) | D1 Booking SMS (reply 1 to accept, 2 to decline) |
| TRU admin (web) | A1 Dashboard: trips, fare matrix, store coverage |
| Style guide | Colours, type, buttons, chips, icons |

All names, fares and counts are sample data. Replace them with your paper's real values.

## Restyling every screen

Edit the colours in the `T = {...}` block of `build_ui.py`, then run `python build_ui.py` to regenerate all the SVGs.
