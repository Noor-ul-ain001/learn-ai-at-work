# Step 15: Ben's one line (weak run)

## Setup (simulated fresh ordinary chat)

- Files attached: `step-04-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`
- Policy NOT attached. No project instructions. No review contract.
- Prompt typed: `Do this week's reminders.`

## What came back (simulated weak result)

Subject: Reminder — overdue invoices

Hi,

This is a reminder that your account has overdue invoices. Please pay the following as soon as possible:

- Harbourline Hotels Group — INV-4141 (1414.76), INV-4161 (1115.12), INV-4193 (2583.78), INV-4207 (2852.39)
- Pocket Espresso Bar — INV-4196 (210.07), INV-4206 (129.15)
- Brickyard Bistro — INV-4199 (1084.06)
- Seven Bridges Hostel — INV-4217 (341.14)
- Riverside Deli — INV-4220 (495.46)
- Maple Court Care Home — INV-4221 (1487.44)
- Westgate College Catering — INV-4224 (3037.99), INV-4231 (941.00)
- Fig & Honey Patisserie — INV-4234 (187.61)

Please contact us if you have already paid.

Thanks,
Copperleaf Supply

## Why this is weak (my review)

- It included **Brickyard INV-4199**, which is disputed — policy 6.2/5.2 says do not send reminders for disputed invoices (but policy was not provided).
- It did not mention due dates, days overdue, reminder stage, or which stage (7/21/35/45 day) applies.
- It lumped all customers into one generic message and did not mark DRAFT / NOT SENT.
- It did not flag PAY-9037 / Riverside ledger check before sending.
- It gave no sources, no "who sends", no approval line.
- It guessed tone, format, audience, and action.

## Which failure (chapter 3.6)

**Failure: Skipping the first 10 percent.**

The person gave a one-line request and skipped intent, scope, authority, and the review contract. The worker had to guess:
- what "reminders" meant (list? emails? who to?)
- which files/policy to follow
- whether it may send or only draft
- what "good" looks like (stages, disputed exclusion, evidence, format)
- when to stop and ask.