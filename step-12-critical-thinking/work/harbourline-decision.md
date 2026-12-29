# Harbourline decision note (draft)

**To:** Rosa (Finance Manager) and Amira (Owner)  
**From:** Finance team (draft prepared with AI assistance; checked by learner)  
**Date:** 29 December 2026 (report context: Monday 2 November 2026)  
**Subject:** Harbourline Hotels Group (C001) — overdue balance, hold rule, and delivery decision

**Draft — not sent. A person must review and decide.**

## 1. Recommendation

**Recommend: place Harbourline on credit hold now (policy 4.1 / 5.1), pause new deliveries until Rosa approves a written payment plan or payment is received, and tell Amira the same day.**

This is not a suggestion to stop all contact. It is a controlled, policy-required hold path: explain the reason clearly, keep the door open for a written payment plan approved by Rosa (and Amira where policy requires), but do not keep extending credit while the oldest invoice is already past the 60-day hold trigger.

## 2. Evidence (checked)

| Evidence | Source | What it shows |
| --- | --- | --- |
| Customer record | `copperleaf/customers.csv` (C001) | Harbourline Hotels Group, credit limit 25,000.00, 30-day terms, status "Active - under review". |
| Open overdue invoices (checked figures) | `step-04-three-deliverables/work/claude/figures.csv` (report 2026-11-02) | INV-4141 1,414.76 due 2026-08-22, 72 days overdue; INV-4161 1,115.12 due 2026-09-05, 58 days; INV-4193 2,583.78 due 2026-09-25, 38 days; INV-4207 2,852.39 due 2026-10-04, 29 days. |
| Open invoice also in source | `copperleaf/invoices.csv` | INV-4238 2,245.74 due 2026-10-28 is Open (5 days overdue). Total open balance = 10,211.79. |
| Hold rule | `copperleaf/policies/credit-and-collections-policy.md` s.4.1 | Hold when any invoice is more than 60 days overdue, OR when total balance is more than 10% over credit limit. |
| Hold trigger check | Calculation | INV-4141 is 72 days overdue (>60) so the hold trigger is met. Balance 10,211.79 is 40.85% of 25,000 (not over limit). |
| Approval/sign-off | Policy s.4.3, s.5.1, s.11 | Finance Manager approves hold. Owner told same day for any account on hold with a credit limit above 10,000 (Harbourline is 25,000). 45+ days needs final notice signed by Finance Manager; 60+ days means hold. |
| Customer email | `copperleaf/emails/01-harbourline-payment-delay.md` (29 Oct 2026) | Harbourline apologised, blamed a new finance system, promised to pay all open invoices by end of November or proposed half Nov / half Dec, and asked to keep deliveries going. |
| Payment record checked | `copperleaf/payments-week-44.csv` | No Harbourline payment appears in week-44 payments. No payment-plan approval is on file. |

## 3. Why this recommendation

- The policy hold trigger is already met (INV-4141 is 72 days overdue). Waiting without action would ignore section 4.1.
- Harbourline is a big account (25,000 limit, 10,211.79 open), so the risk matters, but the decision must follow policy, not fear or pressure.
- The customer gave a promise by email. A promise is not the same as money received. Keeping deliveries going before any payment/approved plan would increase Copperleaf's exposure.
- A fair middle path is possible: pause new credit/deliveries under hold, but give Harbourline a clear route back (pay the oldest overdue amount now, or sign an approved payment plan with dates and amounts).

## 4. Assumptions

- The checked figures and invoices.csv are the current source for open balances as of 2026-11-02.
- No Harbourline payment has been received after the files checked (week 44 file shows none). This needs a live ledger/bank check before the final decision.
- The 29 Oct email is genuine business correspondence (it is in the bootcamp files; in real life we would confirm through normal contact).
- "Keep delivering" means extending more credit; the hold would stop new deliveries/orders until resolved.

## 5. Trap review

| Trap | How I checked it |
| --- | --- |
| **Taking the AI's answer as-is** | I did not accept a draft without checking. Every load-bearing point is traced in `work/harbourline-fact-check.md`. |
| **Framing / pressure** | Harbourline's email asks to "keep our deliveries going" and gives a reason (hotels fully booked). That is understandable, but it does not remove the 60-day policy trigger. I considered it as context, not as approval. |
| **Sunk cost / relationship bias** | "Big customer" and "they usually pay" are not evidence. The decision uses the actual overdue days, balance, and policy. |
| **Missing evidence / weak proof** | The promise to pay by end of November is not proof of payment. No bank receipt or approved plan is in the files. |
| **Out-of-date or local context** | I checked the report date (2026-11-02), policy version (v4.0), and the latest checked figures. A live bank/ledger check is still needed before action. |

## 6. What would change my mind

**I would change the recommendation from "hold now" to "conditional hold / controlled delivery" only if all of these are true:** (1) Rosa confirms a real payment has been received (bank/ledger proof) that clears INV-4141 and brings the account below the 60-day trigger, or at least a written part-payment is received now; (2) Rosa and Amira approve a written payment plan with clear dates/amounts for the remaining balance; and (3) the account stays within an agreed limit during the plan. Without proof of payment or an approved written plan, the hold should stay.

## 7. Who decides

- **Rosa (Finance Manager)** decides whether to place the hold and whether to accept any payment plan (policy 4.3, 11).
- **Amira (Owner)** must be told the same day because Harbourline's credit limit is above 10,000 (policy 4.3). Amira also approves exceptions/credit-limit decisions (policy 11).
- **The AI/this note does not decide.** It is a checked draft for the people named above.

## 8. Suggested next step (for Rosa/Amira)

1. Confirm live ledger/bank: has any Harbourline payment arrived after 2 Nov 2026?
2. If no payment received, place hold per policy 4.1 and prepare a clear draft message (approved by Rosa) explaining the hold and the payment/plan needed. Do not send it without approval.
3. Tell Amira same day (credit limit is above 10,000).
4. Do not resume normal deliveries until the trigger is cleared or a written payment plan is approved by Rosa/Amira.
