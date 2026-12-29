# Brief 02 — A sheet for Ben (overdue customers)

## Prompt I gave

> From step-04-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx.

## Result

Saved: `work/briefs/02-overdue.xlsx` (source: `step-04-three-deliverables/work/claude/figures.csv`).

| customer_id | customer_name | balance_open_total | overdue_amount | oldest_days_overdue |
| --- | --- | ---: | ---: | ---: |
| C001 | Harbourline Hotels Group | 7966.05 | 7966.05 | 72 |
| C019 | Westgate College Catering | 3978.99 | 3978.99 | 15 |
| C024 | Maple Court Care Home | 2763.49 | 1487.44 | 16 |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 19 |
| C010 | Riverside Deli | 495.46 | 495.46 | 17 |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 37 |
| C025 | Fig & Honey Patisserie | 708.88 | 708.88 | 8 |
| C005 | Morning Tide Coffee | 448.46 | 202.72 | 5 |
|  | **TOTAL (overdue amount)** |  | **17765.64** |  |

_Notes:_ Balance uses each customer's total open amount from the figures file (including not-yet-due rows for that customer). Overdue amount excludes not-yet-due and excludes disputed INV-4199 (Brickyard, handled separately per policy 6.2). 8 customers.

## Check prompt

> Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

**Check answer:** Used only `step-04-three-deliverables/work/claude/figures.csv`. All amounts/days come from that file. No guesses. No other file changed; the xlsx was created at the requested path.

## My check

- Re-added overdue (non-disputed, days_overdue > 0) total from figures.csv: **17,765.64** across **8** customers. ✅
- Opened source row: INV-4141 Harbourline 1414.76, 72 days overdue in figures.csv. ✅
