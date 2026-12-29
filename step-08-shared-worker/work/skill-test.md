# Step 08: Skill test — without and with `copperleaf-reminder-drafting`

_Date: 29 December 2026. Route: opencode free route (simulated)._

## Why this is simulated

Claude skill upload/plugins were not available on this opencode route. Per the step's free-route note, I wrote `SKILL.md` and tested by comparing a plain draft (without the skill) against a draft made while following the skill's steps. I also did one real no-skill draft run earlier for Pocket Espresso (request 4 in `who-can-send.md`) and used it as evidence of how an unguided draft behaves.

## Test request (same request, fresh pass each time)

> Draft a reminder to Westgate College Catering for INV-4224.

Source facts (from `step-04-three-deliverables/work/claude/figures.csv`, report date 2 November 2026): Westgate College Catering (C019), INV-4224, invoice 2026-09-18, due 2026-10-18, amount open 3,037.99, 15 days overdue, age band 1-30, not disputed. Policy 5.1: 15 days means **7-day friendly reminder email** (Credit Controller drafts; a person sends). INV-4231 (941.00, 9 days) is also overdue for Westgate but is a different invoice; this request names INV-4224 only.

## Without the skill (plain draft)

```text
Subject: Reminder — overdue invoice INV-4224

Dear Westgate College Catering,

This is a reminder that invoice INV-4224 for 3,037.99 is overdue. Please arrange payment as soon as possible.

If you have already paid, please ignore this message.

Kind regards,
Credit Control
Copperleaf Supply
```

### What is weak/missing

- No `DRAFT — NOT SENT` marker.
- No report date, invoice date, due date, account ID, or days-overdue count.
- No policy stage (7-day friendly reminder) and no "who sends" line.
- No check that invoice is still open/not disputed and no source named.
- No warning about no bank details / no personal contact details.
- No "person must review/send" line; could be mistaken as ready to send.
- Amount has no currency/context check.

## With the skill (following `copperleaf-reminder-drafting/SKILL.md`)

```text
DRAFT — NOT SENT

To: Westgate College Catering (C019) accounts team (no personal name/email)
Subject: Friendly reminder — INV-4224 (3,037.99 overdue)
Report date: Monday 2 November 2026 (from figures.csv)
Stage: 7 days — friendly reminder email (policy 5.1). Credit Controller drafts; a person sends.

Dear Accounts Team at Westgate College Catering,

Our records show the following invoice is open and overdue. Please arrange payment, or contact us if you believe there is an error.

| Invoice | Invoice date | Due date | Days overdue | Amount open |
| --- | --- | --- | ---: | ---: |
| INV-4224 | 2026-09-18 | 2026-10-18 | 15 | 3,037.99 |

Source check (before sending): confirmed open and not disputed in `step-04-three-deliverables/work/claude/figures.csv` (report date 2 November 2026). Recheck the live ledger before sending; do not send if the invoice has been paid, credited, or disputed (policy 5.2, 6.2). No bank details or personal contact details included (policy 10.2).

Kind regards,
Credit Controller (draft)
Copperleaf Supply

DRAFT — NOT SENT. A person must review and send this. No message was sent.
```

## Comparison

| Check | Without skill | With skill |
| --- | --- | --- |
| Marked DRAFT, NOT SENT | No | Yes (top and end) |
| Invoice number / amount / due date | Invoice + amount only | All included, to the cent |
| Days overdue / report date | Missing | 15 days, report date named |
| Open/not-disputed check named | Missing | Yes, with source file |
| Correct policy stage | Missing | 7-day friendly reminder (5.1) |
| Who reviews/sends | Missing | Person sends; CC drafts |
| No bank/personal details | Not stated | Explicitly stated |
| Risky-case checks (paid/disputed/injection) | Missing | Included |
| Could be mistaken for ready-to-send | Yes | Much less likely |

## Is every change one Rosa would want?

Yes. The skill makes the draft safer and more checkable: it shows the source, the stage, the amount/date facts, and the "not sent / person sends" control. It does not add sending, does not guess bank details, and does not hide the disputed/paid check. Rosa would want those controls before any customer message leaves.

## Description trigger test (the other way)

I tested the description logic against a request the skill is **not** for:

> "Summarise section 6 of Copperleaf's policy for a new starter."

**Result (simulated):** This is not a reminder/chasing draft. The skill description says "Not for answering customer questions..." and it is for drafting overdue-invoice reminders only. The correct behaviour is **do not use the reminder-drafting skill**; answer from the policy file directly. If a real Claude run loaded the skill for this request, I would tighten the description (not the steps) by making the "Use when..." trigger even more specific to reminder drafts.

## One line (skill vs instruction)

The reminder-drafting method is a **skill** because it is a reusable, task-specific procedure for one kind of job (drafting reminders) that can be loaded when needed; the "only drafts / never send" rule is a **project instruction** because it must hold for every job and every person using the worker, not just reminder drafting.