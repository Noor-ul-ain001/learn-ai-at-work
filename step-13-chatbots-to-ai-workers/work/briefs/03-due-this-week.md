# Brief 03 — What falls due this week (2–6 Nov 2026)

## Prompt I gave

> From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.

_(Used the checked figures source: `step-04-three-deliverables/work/claude/figures.csv`.)_

## Result

Source: `step-04-three-deliverables/work/claude/figures.csv` (due dates checked).

| Invoice | Customer | Due date | Amount open |
| --- | --- | --- | ---: |
| INV-4247 | Bluebell Tea House (C002) | 2026-11-04 | 50.50 |
| INV-4251 | Corner Cup Coffee Co. (C011) | 2026-11-06 | 818.52 |
|  | **TOTAL** |  | **869.02** |

Note: INV-4247 is 50.50 open after the confirmed part payment (PAY-9035, 50.49 applied per Rosa's decision); the original invoice amount was 100.99.

## Check prompt

> Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

**Check answer:** Used only `step-04-three-deliverables/work/claude/figures.csv`. Due dates and amounts come from that file. No guesses. No files changed.

## My check

- Filtered figures.csv for due dates 2026-11-02 to 2026-11-06: only INV-4247 and INV-4251. Total 50.50 + 818.52 = **869.02**. ✅
- Opened source row: INV-4251 Corner Cup Coffee Co., due 2026-11-06, amount_open 818.52. ✅
