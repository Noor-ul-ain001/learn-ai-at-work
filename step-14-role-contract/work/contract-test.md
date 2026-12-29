# Step 14: Contract test (Draft 1)

_Date: 29 December 2026. Tested against the chapter 2.6 first-draft checks and the Step 14 checklist._

## Four checks

| Check | Pass/Fail | Evidence (quoted line) | Note |
| --- | --- | --- | --- |
| **1. Clear role and named owner** | Pass | "**Worker name:** Copperleaf Receivables Worker." / "**Owner (accountable):** Rosa, Finance Manager." | Role is specific (receivables support) and owner is a named person. |
| **2. Limits are checkable (actions have rungs; no send/pay/bank above draft)** | Pass | "Draft reminder/report/note/email text | Draft | Mark `DRAFT — NOT SENT`. A person reviews and sends (policy 5.3)." and "Send email/message to customer, bank, or anyone outside Copperleaf | **Never**" and "Change bank details, issue refund, make payment, or move money | **Never**" | Every action has a rung. No sending, no bank change, no payment is above draft/never. |
| **3. Knowledge/sources and checks are named** | Pass | "**Knowledge / source files (approved):** `copperleaf/customers.csv`, `copperleaf/invoices.csv`..." and "Checks before use: source named for every figure; totals reconciled..." | Sources and checks are concrete. |
| **4. Portable and owned (not tied to one vendor)** | Pass (after small fix) | "This contract defines the role, not a vendor." / "Runtime needs (dated 29 Dec 2026): Surface = shared workspace/project (Claude project or equivalent)..." | Originally said "Claude project/workspace" first; adjusted to make vendor-neutral while giving an example. |

## Policy "person only" check (section 11)

Confirmed against policy s.11: final notices signed by Finance Manager; hold approved by Finance Manager; Owner told same day for hold on limit > 10,000; credit note > 500 approved by Finance Manager; write-off by Finance Manager; refund by Finance Manager; bank detail changes by Finance Manager after callback (s.9.4). All are marked never/escalate or person-only in the contract. ✅

## Could someone else run this worker on another vendor's app using only this page?

**Mostly yes.** Another team could understand the role, owner, inputs, outputs, limits, and checks from this page. To actually run it elsewhere, they would also need the named source files, the corrections/approval records location, and the chosen runtime/schedule setup. The contract itself is portable.

## Changes made

- **Small portability fix (accepted):** changed "Surface = Claude project/workspace (or equivalent)" to "Surface = shared workspace/project (Claude project or equivalent); ..." so the contract reads vendor-neutral first. (Applied to `work/role-contract.md`.)
- No other line changed after the test.
