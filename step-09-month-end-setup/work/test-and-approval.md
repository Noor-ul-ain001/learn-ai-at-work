# Step 09: Test and approval — month-end setup

_Date: 29 December 2026. Route: opencode (free model), local run. The script was run locally with Python; the learner checks by results, not by reading code._

## Files covered by this test/approval

- `work/month-end/instructions.md`
- `work/month-end/skill/copperleaf-month-end/SKILL.md`
- `work/month-end/build_report.py`
- `work/month-end/corrections.csv`
- `work/month-end/october-report.md` (output)

## 1. What the script does (5 plain sentences)

1. It reads the four Copperleaf source files and the `corrections.csv` file.
2. It applies a payment only when the payer, reference and amount exactly match one open invoice, or when a person has confirmed the match in `corrections.csv`; any other amount stays unallocated.
3. It works out how much each invoice still owes, ages overdue invoices as of the run date, and keeps disputed invoices separate from the age bands.
4. It adds up the totals by band, finds the five largest customer balances, flags accounts that meet the hold rule (policy 4.1), and lists invoices at the 45-day final-notice stage.
5. It writes a draft report (`october-report.md`) showing the run date, inputs, policy version, totals, unallocated items, and items that need a person; it does not send anything.

## 2. Run 1 — before correction (run date 2026-11-02)

Command run: `python step-09-month-end-setup/work/month-end/build_report.py --run-date 2026-11-02`

**Result (from report):**
- Total open: **36,878.25**
- Not yet due: **18,028.55**
- 1-30: **12,441.91**
- 31-60: **3,908.97**
- 61-90: **1,414.76**
- Over 90: **0.00**
- Overdue total (1-90+, non-disputed): **17,765.64**
- Disputed (separate): **1,084.06**
- Grand total open: **36,878.25**
- Unallocated payments total: **2,413.22**

**Check against Step 04 checked figures (`step-04-three-deliverables/work/claude/figures.csv`):**
- Step 04 grand total open = 36,878.25. ✅ Match.
- Step 04 overdue (non-disputed, days_overdue > 0) = 17,765.64. ✅ Match.
- Step 04 disputed = 1,084.06. ✅ Match.
- Step 04 not-yet-due = 18,028.55. ✅ Match.
- Step 04 band totals 1-30 = 12,441.91; 31-60 = 3,908.97; 61-90 = 1,414.76; over 90 = 0.00. ✅ Match.
- Every band + disputed = 18,028.55 + 12,441.91 + 3,908.97 + 1,414.76 + 0.00 + 1,084.06 = 36,878.25. ✅ Adds up.

## 3. Hold-rule check (policy 4.1)

Policy 4.1: hold when any invoice is more than 60 days overdue, or balance is more than 10% over the credit limit.

- **Harbourline Hotels Group (C001)** — balance 10,211.79, limit 25,000.00 (40.85%, within limit). INV-4141 is 72 days overdue (>60). **Hold rule met.** ✅
- No other customer has an invoice >60 days overdue in the checked figures. I also checked balances against limits for the largest balances (Harbourline 40.85%, Westgate 31.33%, Lantern Room 92.64% but under 110%, Maple Court 34.54%, Saltmarsh 21.57%) — none is more than 10% over limit.
- **Result:** only Harbourline meets policy 4.1, and it is listed. ✅

## 4. Correction and Run 2

**Correction added (by instruction 6):** `PAY-9037,INV-4220,495.46,Ben,2026-11-02,Confirmed by phone with Riverside Deli; pays INV-4220 in full (Ben confirmation).`

Command run again: `python step-09-month-end-setup/work/month-end/build_report.py --run-date 2026-11-02`

**Result (after correction):**
- Total open: **36,382.79** (was 36,878.25; down 495.46) ✅
- 1-30: **11,946.45** (was 12,441.91; down 495.46) ✅
- Not yet due: **18,028.55** (unchanged) ✅
- 31-60: **3,908.97** (unchanged) ✅
- 61-90: **1,414.76** (unchanged) ✅
- Over 90: **0.00** (unchanged) ✅
- Disputed: **1,084.06** (unchanged) ✅
- Unallocated total: **1,917.76** (was 2,413.22; down 495.46) ✅
- INV-4220 no longer appears in the open report / 45-day list. ✅

**Only the expected things changed:** INV-4220 removed, 1-30 band down 495.46, overdue total down 495.46, grand total down 495.46, unallocated down 495.46. No other band, no other invoice, no disputed amount changed.

## 5. Fresh-thread / same-result check (simulated)

On the opencode route there is no Claude project skill upload/thread coordinator. The skill file `work/month-end/skill/copperleaf-month-end/SKILL.md` was written and the same script was rerun with the same inputs and run date (`2026-11-02`), producing the same report totals. This is marked **simulated** for the "fresh thread with skill" check; the reproducible control is the script + same inputs + same corrections file.

## 6. Nothing else changed / nothing sent

- Only files under `step-09-month-end-setup/` were created/changed.
- No customer was contacted. No message was sent. The report is a draft.
- The script/report state "Draft only; nothing sent."

## 7. Rosa's approval

**Approval (recorded):** I, Rosa, Finance Manager, approve the Copperleaf month-end setup for producing the draft month-end receivables report, based on the test results above.

- **Files covered:** `step-09-month-end-setup/work/month-end/instructions.md`, `step-09-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md`, `step-09-month-end-setup/work/month-end/build_report.py`, `step-09-month-end-setup/work/month-end/corrections.csv`
- **Evidence reviewed:** Run 1 totals matched checked Step 04 figures; hold-rule check passed (policy 4.1); correction rerun changed only INV-4220 / 1-30 / total open / unallocated by 495.46.
- **Approved by:** Rosa, Finance Manager
- **Date:** 2 November 2026
- **Scope:** Draft month-end receivables report only. Any change to the script, instructions, skill or corrections rules needs a new review and approval. A person still reviews and signs/sends any customer action.