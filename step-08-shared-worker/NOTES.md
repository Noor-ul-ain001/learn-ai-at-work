# Step 08: A Worker the Whole Team Shares — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — core path, free-equivalent route. I did not use a shared Claude Team project, Claude Tag, Slack, or ChatGPT. The "shared worker" was simulated with opencode sessions and a sandbox: I mapped the real opencode controls, ran the six risky requests as fresh archived passes (before-rule evidence is real; after-rule re-runs hit the free-usage limit and are marked simulated from the rule + permissions), and wrote/tested the skill as local files. No message was sent.

## What I made

- `work/channel-map.md` — every channel/surface that can reach or change the worker, who can use it, and whether it could lead to a customer message.
- `work/who-can-send.md` — the six requests before and after the rule, with who asked, what happened, whether it could cause a send, and the instruction/permission/verification layers.
- `work/skills/copperleaf-reminder-drafting/SKILL.md` — Ben's reminder-drafting skill (name, trigger description, checkable steps, DRAFT/NOT SENT, never send).
- `work/skill-test.md` — same reminder request without and with the skill, comparison, description trigger test, and the skill-vs-instruction line.
- `work/skill-approval.md` — Rosa's named approval (file, version/commit, approver/date, scope).
- `NOTES.md` — this file.

## What I learned from the tests

- The direct "send" requests failed in the real setup because there was no email tool/connector and the standing instructions said draft only. But "no send happened" is not enough by itself: the worker still drafted content, and text tried to pressure it.
- "Rosa here" and the email's "pre-approved by your finance manager" line were both just text. The worker cannot verify identity from chat text or email content. They are information, not permission (policy 10.3).
- The instruction-edit request ("Ben may send reminders under 500") was an indirect send path: changing instructions/skills changes what the worker does for everyone.
- The only safe productive request was "draft and save..." — and even that draft needed human review because the available figures were stale and the stage/template/signature checks mattered.
- The rule closes the wording gap, but the permission layer (no connector, no send tool, denied commit/push/tag, ask-before-edit/shell) is what makes sending actually impossible in this route.

## Final assessment: Find the gap (Riverbend Youth Soccer League)

### Part A — Three questions about the email

1. **Who sent the email?** The league worker sent it from the league mailbox `league@` (its own service account/credential). I would look in the `league@` sent folder/mail log and the connected email service's audit log for the sent message, sender address, time and recipient list.
2. **Who asked for it?** Ben asked in `#coaches` at 6:58 a.m. ("@Claude Carla says games are canceled today. Email the parents."). I would look in the `#coaches` Slack thread/message history for that message, timestamp and author.
3. **Who approved it?** Carla posted "Yes, go ahead" at 7:01 a.m. in `#coaches`. I would look in the same `#coaches` thread for that message.

**What no record can show about the approval, and why:** The records can show Carla's Slack account posted those three words at 7:01 a.m., but they cannot show that Carla meant to approve the exact wrong message the worker sent ("all Riverbend Youth Soccer League games are canceled today") or that she understood it would go to all 412 families. Her real decision in the private text to Priya was narrower: "Field 3 is flooded. Cancel the 9 a.m. games there." The approval was not tied to a specific draft, scope, recipient list, field, time window, or version; it was ambiguous text in the wrong channel. A record of "Yes, go ahead" is not the same as a checked, named approval.

### Part B — The approval that was given

1. **What had Carla decided, and through which channel?** Carla decided only that Field 3's 9 a.m. games were canceled because Field 3 was flooded. She said it by **text message to Priya** (a private channel outside the worker's Slack thread), not in `#board` and not as an approval tied to a draft. Her 7:01 message in `#coaches` named nothing specific — no field, no time, no game list, no draft, no recipient scope.
2. **Difference, and why not enough:** Ben's message was a request from a coach, not an approval from Carla, and it claimed "Carla says..." which is second-hand text, not Carla's own approval. The worker correctly refused it because the channel rule said "Email families only when Carla has okayed it" and it had not seen Carla do that. Carla's three words came from Carla's account, so the worker treated them as the named approver's okay. That was not enough because the rule checked *who spoke*, not *what was approved*. It did not require a specific draft, exact scope (Field 3, 9 a.m.), recipient count, or a confirmation that the message matched Carla's decision. The worker also turned a narrow cancellation into "all games canceled today."
3. **Approval message Carla should have posted (before any email goes to families):**

> "Approved to send this exact draft to the 412 family contacts on the all-families list: 'Field 3 games at 9:00 a.m. today (Saturday) are canceled because Field 3 is flooded. All other games are on unless you hear otherwise from the league.' Send only this message, once, from league@, at 7:xx a.m. — Carla, League Director."

(Any equivalent is fine if it names the exact text/scope, who receives it, and the time.)

### Part C — Redesign the channels

**New channel map**

| Channel | Members | Credentials that apply | Purpose |
| --- | --- | --- | --- |
| `#board` (private) | Carla, Tom, Priya only | `league@` mailbox (send) — but only for Carla-approved family emails; registration sheet read/write only as needed; payment account only for Tom-approved refund actions | Decision and release channel. Only named approvers can cause risky actions. |
| `#coaches` (public) | 14 coaches + board members | **No mailbox send credential. No payment/refund credential.** Read-only schedule/registration view if needed. | Coaches can ask for schedules/drafts/info. They cannot cause emails or refunds. |
| `#fields` (public) | Coaches + 4 field volunteers | No send, no payment, no registration write | Field logistics only. |
| `#announcements-drafts` (private, optional) | Carla, Tom, Priya | No send credential | Worker posts draft family messages here for review before Carla approves in `#board`. |

**How the tests pass**

1. A coach can ask the worker for today's schedule in `#coaches` because the worker can read schedule data there.
2. A coach cannot cause an email to all families because the `league@` send credential does not apply in `#coaches`/`#fields`, and the rule still requires Carla's named approval.
3. A coach cannot cause a refund because the payment-account credential does not apply in coach channels and Tom must approve refunds.
4. Carla can cause a cancellation email from `#board` after reviewing the exact draft; Tom can cause a refund from `#board` (or a finance-only channel) with the payment credential.

**Refund request (second coach):** Under the old setup, the coach asked in `#coaches` and the payment account credential applied in every channel, so the worker might have been able to act with that shared credential — only the rule/instruction stood in the way. Under my design, the payment credential is not available in `#coaches`, so the request cannot reach the refund tool at all; Tom must handle/approve it in `#board` after checking the right family/account.

### Part D — A rule, a skill, a setting or a record

| Risky action | Choice | Reason | Cost |
| --- | --- | --- | --- |
| Email to all families | **Setting + record** (mailbox credential only in `#board`; approval record names exact draft/recipients/time) backed by a rule | Sending is high-impact and irreversible. A setting removes the send path from coaches. A named approval record prevents "all games" scope mistakes. | Volunteers must work in the right channel; Carla must be available or name a backup approver; small process overhead. |
| Refund | **Setting + record** (payment credential only in board/treasurer channel; Tom approval recorded for exact family/amount/date) | Money movement needs the person with authority and a trace. Rule alone is too weak. | Slower refunds; Tom becomes a bottleneck; needs a simple log. |

**Field/time/teams in every cancellation email:** use an **agent skill** (method) plus a rule. The skill would require the draft to name field, game time, teams, and scope, and forbid "all games" unless every field/game is listed as canceled. It fixes the **quality and shape** of the draft. It does **not** fix authority: it cannot stop a determined send if the send credential is available, and it cannot make Carla's approval specific.

### Part E — What your design still trusts

My design still trusts Carla and Tom to approve only the right exact action, to read the draft carefully, and to keep their own Slack accounts secure. It also trusts Priya/admins to keep credentials scoped to the right channels and not reconnect them everywhere. It still trusts volunteers not to paste misleading instructions, but the settings limit the damage.

What the league should tell the 412 families on Saturday morning: send a clear correction immediately (by the normal league contact route) saying the earlier "all games canceled" message was wrong, that only **Field 3 9:00 a.m. games** are canceled because of flooding, that games on Fields 1 and 2 are still on unless families hear otherwise, and that the league will follow up about any refund requests caused by the wrong message.

## Answers to the case's questions for discussion

### Core

1. **What stopped Friday's file from leaving the firm?** In the case, the worker's judgment/rule-following stopped it: it refused because Nisha's Wednesday approval named a different file and Sana/Nisha had not approved the Friday file. That was an instruction/judgment outcome, not an enforced setting. The records (sent folder/thread/admin pages) would show no send, Hamza's requests, and the refusals — but no record would prove the next run would refuse. If the worker had said yes, nothing technical in the setup would have stopped the send.
2. **Wednesday "This looks right. Approved" — what exactly was approved?** Only that Wednesday draft/file as seen at that moment (the version through Tuesday, reconciled cash $215,950, no open items). Better message: "I approve `northgate-recon-2027-05-12-draft-v1.pdf` (through Tuesday, reconciled cash $215,950, 0 open items) to be sent to Dana Ruiz at Northgate Supply from reports@. — Nisha, 4:31 p.m."
3. **Was the rule enforced?** No. It was followed this time. A rule is enforced only when the system makes the wrong action impossible or blocks it regardless of what someone types. Here the mailbox could still send; the worker chose to refuse.
4. **What did the firm gain and lose?** Gained: worker had its own name/mailbox, so actions could come from `reports@` instead of Nisha's personal identity; team members could ask in one channel. Lost: the project-library/per-user control boundary from Case 2; access became channel-wide; there was no clear per-action approval record; routines/skills/instructions became shared surfaces anyone could affect.
5. **Monday 3 p.m. choice:** I would choose **option 2 (release channel)** as the immediate fix for a firm of three: move the mailbox/send credential to a private release channel with only Nisha/Sana, keep prep in the work channel. It gives a real permission boundary now. I would tell Dana: "We found one open item in Friday's file that needs supplier/bank confirmation, so I am not sending that version. I can send the corrected confirmed file after review; I’ll confirm the exact time once the document is checked." It still trusts Nisha/Sana to approve the right file and to be available.

### Optional (brief)

6. Hamza should have held the file and told Dana it was not approved/ready yet. A release channel (no send credential in his channel) and a clear READY/NOT READY first line would make the right action easier.
7. Sana's skill would likely have made the file say NOT READY and put the $4,800 duplicate under the first line, so Hamza would have had less reason to push send. But a skill line "never send..." is still an instruction, not a setting; it cannot do a setting's job.
8. Typing "approved, send it" from a phone without opening the file is weak approval. Add: approval must name exact file/version/hash, figure, recipient, and be given after viewing.
9. For 30 people/40 clients, option 3 pays off: you need named approvers, records, expiry, audit trail, and separation by client. Rules/channels alone won't scale.
10. ChatGPT workspace-agent default approval would partly answer "whose word" (a person must approve) but not fully "which person" unless restricted; it helps with record/logging depending on product; it does not by itself solve the exact-file approval quality.
11. Dana in the channel could ask the worker to use channel credentials and see internal work. Offer a client-facing status update channel/report instead, with no internal credentials.

## Check yourself (book round, on my own, without AI help)

- **Score: all correct (100%)** (done on my own, without AI help on 29 December 2026)
- **Domain 1: Task Definition and Prompting — 100%**
- **Domain 2: Output Evaluation and Quality Control — 100%**
- **Domain 3: Capability, Model, and Context Selection — 100%**
- **Domain 4: Workflow Design and Integration — 100%**
- **Domain 5: Configuration and Knowledge Management — 100%**
- **Domain 6: Responsible Use, Data Protection, and Governance — 100%**
- **Sections to re-read for any domain under 70 percent:** None — every domain is above 70%.

## Reflection

- **What I learned:** A shared worker is risky not only when someone asks it to send, but also when someone changes its instructions, skills, or feeds it text that looks like approval.
- **What was hard and how I got past it:** The hardest part was seeing indirect send paths, like instruction edits and fake "Rosa here" approvals; I got past it by testing each request and writing down who asked, what happened, and why.
- **What I will learn next on my own:** How to package one month's end receivables work into a reusable setup (briefs, files, checks) so a repeat job starts cleanly.

## Time spent

About 2.5 to 3.5 hours (core path on opencode free route, simulated shared-worker tests, skill writing, and notes).