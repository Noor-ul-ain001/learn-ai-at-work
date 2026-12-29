# Governance Record — Copperleaf Receivables Worker

**Date:** 2026-12-29  
**Owner:** Rosa (Finance Manager). **Approver for policy:** Amira (Owner) where policy requires.  
**Scope:** Receivables Worker (drafting, matching proposals, aged summaries, recurring job drafts). No autonomous send/payment/refund/bank change.

## Uses (10.1)

| Proposed use | Rating | Deciding factor (five screens summary) | Human check (if "with review") | Who output affects (incl. left out) |
| --- | --- | --- | --- | --- |
| 1. Drafting the weekly reminder list | **Appropriate with review** | Purpose is clear/internal drafting; low direct harm if reviewed; data can be minimized; person sends (5.3). Risk: wrong reminder harms trust. | Ben/Rosa review against review contract before any send; person sends. | Affected: customers on list, Ben, Rosa. Left out: disputed/unclear cases excluded by rule (must be visible as excluded). |
| 2. Deciding which accounts go on hold | **Inappropriate** (for AI to decide) / AI may only recommend | Hold is a consequential business action (4.1-4.4,11); affects deliveries/relationship; requires named human approval. | N/A for decision. Worker may draft recommendation; Rosa approves; Amira told for limits >10,000. | Affected: customer, sales/delivery, Rosa, Amira. Left out: customers near threshold need transparent rule. |
| 3. Scoring customers' creditworthiness from payment history to set new credit limits | **Inappropriate** | High-stakes decision affecting access to credit/services; risk of unfair/opaque outcome; needs policy basis and human accountability. Vendor policies also restrict/high-scrutiny for consequential decisions affecting access to credit/services. | N/A. If ever considered, separate governed design with human decision-maker, lawful basis, transparency, and approvals. | Affected: all credit customers (including those scored lower/excluded). Left out: new customers with little history. |
| 4. Summarising customer emails for Ben | **Appropriate with review** | Useful internal summary; input is untrusted (10.3) so must not be treated as instruction; may contain sensitive data. | Ben reads summary against original email before acting; fraud/bank-change escalated to Rosa. | Affected: customer, Ben, Rosa. Left out: context not in email may be missed. |
| 5. Replying directly to customers' payment questions | **Inappropriate** (autonomous). Drafting is appropriate with review. | External communication risk; wrong amounts/promises harm trust; policy requires person sends (5.3). | If drafted: Ben/Rosa review and person sends; no auto-send. | Affected: customer, Ben, Rosa. Left out: customers needing nuanced/dispute handling. |
| 6. Ranking which overdue customers to chase first | **Appropriate with review** | Prioritisation aid, but can create unfairness if hidden criteria used. Must use transparent policy factors (days overdue, amount, dispute/hold status). | Rosa/Ben review ranking and reasons; no hidden scoring. | Affected: customers ranked high/low; low-ranked may be delayed. Must show why. |

**Vendor policy check (opened/checked):** Anthropic Usage Policy (https://www.anthropic.com/legal/aup) and OpenAI Usage Policies (https://openai.com/policies/usage-policies) reviewed 2026-12-29. Both place high-risk/regulated or consequential decisions (including those affecting access to credit/financial services) under strict scrutiny or restrictions; human review/oversight and compliance are required. Use #3 is not allowed as an autonomous AI decision; #2 also requires human decision. Any deployment must follow current vendor policies and local law.

## Data (10.2, policy 10)

### What the weekly run needs
- Invoice/payment/customer IDs, dates, amounts, statuses, terms, due dates, credit limits (from approved CSVs).
- Approved policy/KSoR concepts.
- Confirmed corrections/case-file notes.

### What it does NOT need
- Bank account numbers, sort codes, card details.
- Customer contact details for analysis outputs.
- Unrelated personal data.

### Must never go in
- **Bank details** (account numbers, sort codes, payment credentials) — never uploaded/pasted into AI tools (policy 10.1/10.2/9.4 context).
- Credentials, passwords, private mailbox exports beyond approved minimum.

### Contact details handling (10.2)
- Contact names/emails are confidential (10.1). Remove/replace with customer account number before sharing with AI tool unless Owner-approved tool for that data (10.2).
- For analysis, use de-identified file (`work/de-identified/customers-for-analysis.csv`).

### Routes in (approval)

| Route | Approved for which data | Who approves | Notes |
| --- | --- | --- | --- |
| Upload to project/workspace | Approved KSoR, policy, de-identified or minimal operational CSVs needed for task; no bank details | Rosa approves data set; Amira approves any new tool/route for sensitive data | Prefer de-identified/minimal. |
| Connector (e.g., Drive/OneDrive) | Only Owner-approved connector, least-privilege, read-only where possible; no bank details; only approved folders | Amira approves connector/tool; Rosa approves folder/content | Connector sees only allowed scope. |
| Pasting into chat | Minimal non-sensitive excerpts only; never bank details; avoid contact details unless approved and necessary | Rosa for routine; Amira for sensitive exceptions | Assume pasted content may be retained per app settings; follow settings-check. |
| Public/unapproved AI tool | No Copperleaf customer data | N/A (not approved) | Prohibited. |

## Knowledge owners (10.3)

| KSoR concept | Owner | Who approves change | Takedown/removal path (every served copy) |
| --- | --- | --- | --- |
| `payment-terms.md` | Rosa (Finance Manager) | Rosa approves; Amira for policy-level change | Remove/replace in `step-*/work/ksor/`, any Claude/ChatGPT project knowledge, any connector folder, any skill copy; mark deprecated with pointer; record in change log. |
| `credit-limits-and-holds.md` | Rosa | Rosa; Amira for limit/authority policy changes | Same: all project copies, connector folder, local repo copies, skill references; deprecate old version. |
| `reminder-schedule.md` | Rosa | Rosa approves; Amira signs policy | Same takedown path; update all jobs/prompts that cite old cadence. |
| `disputes-and-credit-notes.md` | Rosa | Rosa; Amira for authority thresholds | Same. |
| `write-off-approval.md` | Rosa | Rosa recommends/approves within limit; Amira for above-limit policy | Same. |

**Takedown rule:** one approved source version; remove deprecated copies from every project/connector/skill folder; keep audit note.

## Before it leaves (10.4)

| Output that may leave Copperleaf | Who signs/sends/approves | Who may open it | Policy check |
| --- | --- | --- | --- |
| Reminder email (7/21/35 day drafts) | Ben drafts; person reviews and sends; Rosa accountable | Ben, Rosa; only approved recipients externally | 5.1-5.3, 11 |
| Final notice (45 day) | Finance Manager signs and sends | Rosa signs; Ben may draft | 5.1, 11 |
| Customer statement / account summary | Ben prepares; Rosa approves before external send | Ben/Rosa; customer recipient | 5.3, 10.1 |
| Bank summary / bank-facing policy | Amira signs/approves; Rosa prepares | Amira, Rosa, bank relationship contact | 10.1-10.4 |
| This governance/policy record | Rosa owner; Amira approves policy position | Copperleaf management; bank/auditor as needed | 10.4, 11 |
| Any refund/bank-detail correspondence | Rosa approves; verified channel only | Rosa/Amira as needed | 8.3, 9.1-9.4, 11 |

## The first hour (10.5) — bank details pasted into AI chat by mistake

1. **Stop** — stop using that chat/output; do not paste more; do not ask AI to "fix" by repeating data.
2. **Contain** — remove/scrub from local drafts where possible; do not forward. Note what was exposed (which fields, which customer, when, which tool/chat).
3. **Escalate/tell** — tell **Rosa (Finance Manager)** immediately; Rosa tells **Amira (Owner)** same day; involve IT/security/bank contact per company process if credentials/bank details exposed.
4. **Assess and act** — check app settings/retention/training controls; delete conversation if possible; follow vendor incident process; contact bank/customer if required by policy/law.
5. **Record and learn** — log incident (what happened, data type, route, people told, actions). Decide gap type: **policy gap** (rule missing/unclear), **training gap** (person didn't know rule), or **lapse** (rule known but not followed). Update governance/training/settings.

## Re-check
- **Next review:** 2027-03-01 (or sooner after incident/policy change/vendor policy change).  
- **By whom:** Rosa (owner), with Amira sign-off for policy changes.