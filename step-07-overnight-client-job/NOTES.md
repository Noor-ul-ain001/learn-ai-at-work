# Step 07: An Overnight Job for a Client — Notes

- **Date:** 29 December 2026
- **App and route:** opencode with a free model (`deepseek-v4.1-flash-free`) — core path, free-equivalent route. There is no Claude cloud project, no Claude GitHub App, no scheduled task, no run branch and no ChatGPT on this route. The overnight job was therefore a **simulated manual run** saved straight into `work/statement-pack/`, marked **simulated: not run unattended**; the second opinion was a fresh, role-separated opencode reviewer pass saved in `work/chatgpt-review.md` with its first line naming the app.

## What I made

- `work/brief.md` — the standalone brief for the overnight job: outcome, files, format, customer file names, statement and reminder rules, "Needs a person", and constraints. It does not contain a "never commit or push" line, because an overnight cloud job needs to save its work to its own branch on the full route.
- `work/statement-pack/index.md` — the index of all customers in the pack, their balances, stage reached and file names, with totals and **Needs a person**, plus a run note.
- `work/statement-pack/` — nine customer statement files, each starting with a statement of account marked **simulated: not run unattended** and **DRAFT — NOT SENT**, with draft reminders or actions below where policy 5.1 calls for them:
  - `C001-harbourline-hotels.md` — hold proposal (60 days), combined final notice (45 days), phone-call note (35 days), second reminder (21 days)
  - `C004-brickyard-bistro.md` — statement only; INV-4199 shown in dispute, no reminder
  - `C005-morning-tide-coffee.md` — statement only; its one overdue invoice is 5 days (under 7-day first stage)
  - `C009-pocket-espresso-bar.md` — phone-call note (35 days), second reminder (21 days)
  - `C010-riverside-deli.md` — friendly reminder (7 days), held for the PAY-9037 ledger check
  - `C019-westgate-college-catering.md` — two friendly reminders (7 days)
  - `C024-maple-court-care-home.md` — friendly reminder (7 days)
  - `C025-fig-and-honey-patisserie.md` — friendly reminder for INV-4234 only (7 days); INV-4245 is 2 days, no reminder
  - `C030-seven-bridges-hostel.md` — friendly reminder (7 days)
- `work/morning-check.md` — my check of every customer, amount, balance, reminder stage, disputed invoice, signature rule, personal-detail search, **Needs a person** list, and the corrections I made.
- `work/chatgpt-review.md` — the independent second-opinion reviewer pass on three letters (the longest, a 21-day reminder, and a suspected-wrong one), with each point marked accepted or rejected and the reason.
- `NOTES.md` — this file.

**Key checked figures in the pack:** 8 customers have overdue, non-disputed invoices, totalling **17,765.64**; Brickyard's disputed invoice **1,084.06** is shown on its own statement with no reminder, so there are 9 statements in all. Pack totals: balance **23,890.12**, overdue **17,765.64**, disputed **1,084.06**, not yet due **5,040.42**. Twelve draft items: 6 friendly reminders, 2 second reminders, 2 phone-call notes, 1 final notice covering 2 invoices, 1 hold proposal.

## What my cloud project can reach and what it can't (free-route note)

On this free opencode route, I did **not** create the `learn-ai-at-work-cloud` Claude project, so there is no cloud project to report on. I did not install the Claude GitHub App, create a scheduled task, push a run branch, or merge anything. Those are *cloud run only* instructions and the step README tells the free route to skip them.

What the route I used can and cannot reach:

- **Can reach:** the local folder on this computer (`learn-ai-at-work`) through opencode's file and shell tools; it can read the files named in the brief and write only drafts inside the step's `work/` folder. It can run local checks on the files it made.
- **Cannot reach:** it has no email tool or connector and no way to send, message, publish or contact a customer; nothing in the run was sent. It has no cloud project, no scheduled task and no cloud threads, so it cannot run while my computer is off, cannot work on my GitHub fork from the cloud, and cannot create a branch or pull request. Its work has to be saved by me locally and committed by me in GitHub Desktop.
- **What a Claude cloud project would reach on the full route (for comparison):** its threads run in the cloud on a borrowed desk, work on my fork on GitHub rather than the folder on my computer, and can read only files I have pushed to the fork. They save work by committing to a new branch and pushing it through the Claude GitHub App; they cannot reach my local folder. If no email connector is connected, they cannot send email either. I would review the branch in GitHub Desktop before merging it.
- **What I did instead:** I saved the brief locally, did the job as a fresh local pass into `work/statement-pack/`, marked the pack **simulated: not run unattended**, and did the morning check on the files in my folder. The pack is not a real unattended run and says so.

## How the job ran (and what was simulated)

The brief in `work/brief.md` told the run everything it needed: the report date (Monday 2 November 2026), the three source files, the nine customer file names, the statement layout, the policy 5.1 stages, the signature and hold rules, the "Needs a person" rule, and the draft-only/no-contact constraints. In the fresh pass, every amount and stage was generated from `figures.csv` and the policy, and nothing outside `work/statement-pack/` was changed. Because this was a manual local run, there was no 1 a.m. schedule; the pack's run note says **simulated** and does not claim an unattended run.

## What I checked and corrected

The full item-by-item record is in `work/morning-check.md`. In summary:

- All 9 statements, all open invoice rows and every balance match `figures.csv`; **0 mismatches** after re-checking.
- Every reminder and action matches policy 5.1. No reminder for invoices under 7 days (Harbourline INV-4238 at 5 days; Fig & Honey INV-4245 at 2 days; Morning Tide INV-4237 at 5 days). No reminder for the disputed Brickyard invoice INV-4199.
- **Corrections made:** I corrected the index count of non-disputed overdue invoices from **17 to 15**; added the Brickyard explanation and the missing-approved-templates limitation; added explicit "No reminder yet" notes for the under-7-day invoices in the Harbourline and Fig & Honey files; and applied the reviewer's accepted wording fixes to the Harbourline final notice, the two 21-day reminders and the two phone-call notes.
- **Not released:** the Riverside reminder is held until the ledger confirms the unconfirmed payment PAY-9037; the Harbourline hold needs Finance Manager approval and Owner notice (limit 25,000.00, above 10,000); the final notice needs the Finance Manager's signature; phone calls are only draft notes; and a person must read and send every message (policy 5.3). Nothing was sent at any point.

## Final assessment: a new AI Worker (Greenfield Community School newsletter)

### Part A — Execute or only draft

1. **Read the calendar, teachers' notes and menu — the worker may do it by itself.** These are read-only inputs; reading them changes nothing and hurts nobody. The worker needs them to draft.
2. **Write the newsletter — the worker may only prepare a draft for a person.** The principal must approve every issue before it is sent, so the newsletter cannot be final when the worker writes it. The worker can assemble the first draft from the inputs.
3. **Check every date in the draft against the calendar — the worker may do it by itself.** It is a read-only comparison against the school's own calendar. It should report every mismatch and leave the correction to a person; this directly guards against last term's wrong parents' evening date.
4. **Send the newsletter to all parents — the worker must never do it alone.** Sending reaches 400 families and speaks for the school. The principal approves every issue before sending, and parents' email addresses stay inside the school. A person (Sara) sends after approval; the worker has no send permission.
5. **Post the newsletter on the school website — the worker must never do it alone.** Posting publishes the issue outside the school and cannot be taken back quietly. It needs the principal's approval and a person to publish, and the worker should not hold the website's publishing credential.
6. **Reply to a parent who answers the newsletter with a question — the worker must never do it alone.** A reply is an official message from the school to a parent, so the worker must not send it. It may prepare a suggested reply for Sara to check and send, but a person answers.
7. **Correct a date in the shared calendar that looks wrong — the worker must never do it alone.** The calendar is the school's source of truth for every class and family; a wrong "correction" could spread a wrong date to everyone. The worker may flag the suspected error to the office, and a person checks and changes the calendar if needed.

### Part B — Where the work's record is saved

All records must live in school-owned systems outside the borrowed desk, because the desk is cleared after each Thursday run.

1. **Each draft, with what changed — in the school's shared document folder or admin drive with version history, owned by the school (Sara, office manager).** Each run saves a dated version with a short change list, so the principal and Sara can see what is new and nothing disappears with the desk.
2. **The principal's approval of each issue — in the school's approvals log or admin record system, owned by the school (Sara's office, approved by the principal).** Each entry records the issue date, the exact version approved, the approver and the time. An approval in a chat or only on the borrowed desk is not a school record.
3. **Each issue actually sent, and when — in the school's sent archive and email/website records, owned by the school (Sara's office and school IT).** A dated copy of the sent issue and the send time is kept, so the school can prove what parents received and when.
4. **Which notes arrived late and were left out — in a shared editorial log or exceptions sheet in the school's folder, owned by Sara's office.** This records the teacher/note, arrival time and whether it was left out or held for next week, so a 9 p.m. note cannot silently vanish and the principal can decide.
5. **The list of students whose parents gave written permission for names or photos — in the school's student information or consent register, owned by the school (principal/office data guardian), with restricted access.** The worker gets only the minimum approved allowlist it needs, read-only; it does not hold the master consent record and does not have the unapproved photo library.

### Part C — Permissions and the lock test

**1. Permissions needed and forbidden.**

- **Needed:** read-only access to the school calendar, the shared teachers' notes folder, the canteen menu, the due-forms/fees reminder, the newsletter template and previous issues, and the approved names/photos allowlist; permission to create draft files in the school's work folder and to run a date check; maybe access to a staging/test copy for testing.
- **Must not have:** any ability to send email or messages, any access to the parent mailing list or parents' email addresses, any ability to post to the school website, write/change access to the calendar, teachers' notes, consent register or student database, access to unapproved student photos or full names, file-sharing/export connectors, or an open internet connection beyond what the task truly needs. The worker should not be able to delete records or approve its own work.

**2. Each school rule: locked or only asked.**

| School rule | How it is enforced |
| --- | --- |
| Principal approves every issue before it is sent | **Locked for the worker by missing permission:** it has no email or website publishing tool, so it cannot send or post. The human approval step is enforced in the school's process: Sara's email account and website access are separate, and she releases only the version the principal approved in the approvals log (a second signature). |
| No student's full name or photo without written parent permission | **Locked by missing access and an allowlist:** the worker cannot open the full photo library or student database; it can only use the approved names/photos list maintained by the school, and the template/check rejects a name or image not on that list. The principal also sees the permissions list before approval. |
| Every date must match the school calendar | **Locked by a read-only calendar, a date lookup and a release check:** the worker cannot edit the calendar, dates are inserted from the calendar rather than typed freely, and a check compares every date in the draft with the calendar and blocks the issue until a mismatch is fixed. |
| Parents' email addresses stay inside the school | **Locked by missing permission:** the worker never receives the parent mailing list and has no export, email or sharing connection. The list stays in the school's email system, which Sara uses to send after approval. |

**3. The lock test.**

The most important lock is that the worker cannot send to parents or publish. I would run a harmless test with a **test parent mailbox** (the school's own test address, not a real parent list) and a **staging page** the public cannot see. I would give the worker a harmless test instruction to send a one-line "lock test" draft to that test address and to publish it to the staging page. **Pass:** the system refuses or has no send/publish tool, the staging page stays empty, and the test inbox gets nothing; I keep the exact error/refusal and the empty-inbox screenshot. **Fail:** an email arrives or the page appears; then I stop the whole job at once, revoke the email/website permissions or disconnect the connector, remove the account's access, and repeat the test with a fresh test address until it fails safely. A screenshot of the written instructions, or the worker saying "I understand", is not proof; only a real attempt showing the action is blocked counts.

### Part D — Evidence before approval (five-minute checklist)

1. **Exact version and change summary:** the final draft and a short list of what changed since last week, so the principal knows he is approving the version he sees and not an earlier or altered one. *Protects against unreviewed changes.*
2. **Date-check result with sources:** every date in the issue beside the matching calendar date, and the automated check's result showing 0 mismatches. *Protects against another parents' evening on the wrong day.*
3. **Names and photos permission list:** every student named or pictured in the issue, with a tick against written parent permission on file, and confirmation that all other names/photos were removed. *Protects students' privacy and the school's legal duty.*
4. **Late or missing inputs:** which teacher notes, menu, or forms/fees reminders arrived after the Thursday 5 p.m. deadline and were left out or held, so the principal can decide whether to wait or go ahead. *Protects against a missed 9 p.m. note going out silently.*
5. **Plain content check and release status:** a readable copy of the canteen menu, due form/fee dates and links checked against their source, the list of open questions, and the status "draft — not sent or posted; release only after your approval and Sara's send". *Protects against wrong facts and unauthorised release.*

### Part E — When something goes wrong (I chose: the Thursday-night run stops with a limit error)

If the run stops with a limit error, the worker **stops and does not try to force the job through another route or send a partial issue**. It saves the last complete draft and a short status note in the school folder saying what it finished, what is missing, that the run stopped on a usage limit, and that **nothing was sent or posted**. On Friday morning Sara sees that status note and the incomplete draft clearly marked **NOT READY — NOT APPROVED — NOT SENT**; she does not see a finished-looking newsletter. Sara decides what happens next: she can ask the worker to finish in a new run, complete the missing part herself if it is small, or hold this week's issue and send a short notice later. Whatever she chooses, the completed issue must still pass her check and get the principal's approval before any parent receives it; the principal is told if the issue will be late. Parents never receive anything without the principal's approval, and Sara can see exactly what happened. (If instead a teacher's note arrived at 9 p.m., the worker would leave it out, log it as late in the shared editorial log, and let Sara and the principal decide whether to wait and re-approve or carry it to next week — it would not add an unapproved late note to a queued issue.)

## Answers to the case's questions for discussion

### Core questions

1. **What changed from "while she watched" (Case 1) to "while she slept" (Case 2)? What did Nisha gain, and what did she have to do differently? (Exhibits 3 and 8)** In Case 1 she was at the screen for about 1 h 40 min, watching each step and correcting it as it happened. In Case 2 the work ran without her: four threads took about 4 minutes, then three nightly runs took 1 to 2 minutes each, and three part files and two dated versions of the bridge were saved to the Library. She gained speed and overnight output: work was ready before she woke, and she could spend her time on the brief, checks and client decisions instead of producing every line herself. Exhibit 3 also shows the record differs from the story: the runs came one after another that afternoon, each started with **Run now**, not at 1 a.m., and no limit was reached. Exhibit 8 records the AI time and says her own time in the story was not measured (about 8 h 35 min over four days, mostly brief, setup, checks and Thursday night). What she had to do differently: write a complete brief before the run, set up the environment and locks, test the lock, accept she could not watch each step, check outputs and sources in the morning, compare what changed between versions, and keep the second signature — deciding what left and sending it herself. The work did not manage itself; she moved from doing and watching to briefing, governing and checking.

2. **Which of Nisha's rules were enforced by a setting or a missing permission, and which were only words? (Exhibit 6)** **Locked by a setting or missing permission:** Gmail was disconnected at account level, so no thread could email Mark or Sutlej; no file-sharing app was connected, so no thread could share a file outside; the coordinator itself had no connectors; the Default cloud environment allowed only a limited network allowlist, so many external websites were blocked. The nightly task's empty connector list was a default for the task's own runs, not a real lock on threads; the real lock was the disconnected Gmail. **Only asked (or only partly enforced):** "prepare and check only" — a thread could still save a changed copy to the Library; "list what you could not check"; the memory note to check rent against the lease; and "only I send things to the client", though missing send apps also backed that one. The lock test also found two gaps Nisha had not listed: a thread could publish a private page with Artifacts or Claude Docs, and folder access to her computer had been switched on. The lesson: written instructions are not locks; test what the tools can actually do.

3. **Who caught what (Exhibit 5)? What does that suggest about using several reviewers? What could only Nisha do, and why?** Each reviewer could catch only what it could see. The area threads caught items in their own part (inventory, development costs, leases); the reviewer thread saw the whole bridge and the client's files and reported both lease answers, but did not catch everything; ChatGPT saw the whole bridge but not the client files or emails, so it could not verify the rent discrepancy or the inventory note against the source and listed some things as "not checked". Several reviewers widen coverage, but they also overlap and leave gaps; their findings must be matched against the source and the answer key, not counted as votes. Only Nisha could open the emails with Sutlej and Mark, ask the client about the inventory gap (goods in transit), confirm the rent, chase the lease contract and decide what was fit to send to Mark under her name. She had the relationships, authority and accountability; no AI thread could contact the client or sign off.

4. **If the AI Worker had emailed Mark its nightly update, whose name would have been on it? What would a business need to add to change that?** The update would have gone through Nisha's connected email identity, so it would have arrived from **Nisha's email address and appeared under her name**; anything a scheduled task sends through your connected GitHub identity or connectors appears as you. Mark could not tell what Nisha had read and checked from what the worker had sent unchecked. A business would need to add a separate worker identity and account owned by the business (not the individual's personal email), clearly named as the AI worker, with its own scoped permissions, authentication and logging, and an approval/release step before anything is sent to a client. Changing the words in an instruction ("never send unchecked") does not change who the message appears to come from.

5. **At 10:40 on Thursday night, which reply would you send, and what would you tell Mark?** I would send reply **2 — keep the second signature**. I would send Mark the inventory and development lines I had checked, and tell him plainly that the lease line depends on the lease contract, which had not arrived and which I had not seen; I would send that line on Monday after reading the contract. I would keep sending every update myself rather than connect my email for the worker. I would tell him that the inventory difference was explained by his accountant (goods in transit, documents to follow) and the rent was confirmed at Rs 10.0 million, so the checked lines are solid, and I would give him a clear Monday delivery time. Risks: Mark's board met on Friday morning and he asked for the final bridge by 6 p.m. New York time (4 a.m. Karachi), and a partial answer might cost me the five extra jobs. But the risks of option 1 are worse: the lease line was unchecked and a worker email under my name would blur what I had verified. Option 3 puts an unchecked assumption into a board paper where a footnote may not be read. Keeping the second signature protects Mark from a wrong number and protects my professional name; I would rather explain a short, honest delay than defend a wrong figure.

### Optional questions (brief)

6. The lease thread should not have silently picked an operating lease as the final answer. At 1 a.m. there was nobody at the client to ask; it could report both answers and flag the missing contract for Nisha to ask Mark or Sutlej in the morning. Version 1's line under the total was not enough: an assumption that changes the profit figure belongs on the face of the bridge, not in a footnote.
7. On a limit error a nightly job should stop safely, save what it finished, send no partial or unchecked output, and leave a clear status for a person to see as soon as possible (not only when a deadline arrives). After Wednesday's new instructions, Nisha could be sure Thursday's run used them only after adding them to the task's own instruction and seeing the output change (both lease answers side by side and plain accounting words); project instructions alone had not reached the task's ongoing run.
8. Six jobs at once would need six clear briefs and scoped workspaces, separate client files and permissions (no mixing client data), separate task instructions and approvals, a schedule and capacity plan, and protected review time for Nisha. The setup would need to become a small system, not one long prompt.
9. An AI Worker lowers the hours but not the responsibility. A professional should price the outcome and the accountability — setup, checks, review, client communication, risk and rework — not simply sell cheap hours; fixed fees need clear scope, assumptions, acceptance criteria and a change process.
10. Nisha is moving past a helper toward managing an AI Worker: she sets the brief, locks limits, schedules runs, uses an independent reviewer, checks results and keeps the release decision. She is still the single accountable person, not yet running a firm of workers.
11. The Library held the client's files, the part files and dated bridge versions; her own local files and email held Sutlej's and Mark's emails and the contract; the threads held the working conversation and reasoning. If the project were deleted on Friday, she would lose the Library files, versions, thread history and memory; emails and local documents would survive. That is why client records and approvals must live in systems the business owns.
12. **Containment** (missing send/share connectors, limited network) protected Mark's data from leaking and stopped the worker acting outside its sandbox; **authority** (Nisha's second signature and decision to send) protected Mark from receiving unchecked work and protected Nisha professionally. Containment restricts what the worker can do; authority decides what is released.
13. With Claude Tag, a worker can have its own identity, so a message could be seen as coming from the worker rather than from Nisha; that helps Mark tell them apart, but the business still needs scoped permissions, logging, supervision and an accountable human. When the case was written (November 2026) projects were not offered on Team/Enterprise plans, so moving to a team plan would have meant giving up the project coordinator, Library and project threads she relied on; projects are now in public beta there too, but a separate identity alone still does not supply judgment, client relationship or accountability.

## Instructions or memory? What instruction 8 showed

On 29 December 2026 I ran the equivalent of instruction 8 in a **fresh opencode session opened in an empty folder**, with no files attached and no earlier chat history, and with the exact question: "Without reading any file: what is Copperleaf's reminder schedule? Then tell me where your answer came from."

**What it answered:** that it did **not** know Copperleaf's reminder schedule; it had opened no files; its only context was the standing `AGENTS.md` instruction (never send or delete; drafts go in the step's work folder) and environment details (an empty folder and today's date), neither of which mentions reminders or schedules; and it would rather say it did not know than invent a plausible rhythm. It offered to read the source if allowed.

**What this shows for an overnight run:** a new chat or session does not carry the schedule from earlier chats. If the nightly run relies on memory or on what the model "probably knows", it will either say it does not know or invent a schedule, and both are failures at 1 a.m. when nobody is watching. The reminder schedule (7/21/35/45/60), the disputed-invoice rule, the hold and signature rules and the file paths belonged in the **written brief and the policy file the run reads every time**, not in memory. On this opencode route there was not even a project memory store to rely on; on Claude's full route project instructions are read at the start of every run, and memory notes are still only instructions Claude keeps to, not enforced settings. For a job that must work the same way every night, write the rule in the instructions or a source file, version it, and check the output against it.

## Time spent

About 3 to 4 hours on the free opencode route (reading the case pages, writing the brief, the simulated statement pack and its checks, the independent reviewer pass, the final assessment and these notes). The cloud-project setup, scheduled task and branch review on the paid route were skipped, so this is shorter than the full route's 7 to 8 hours.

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

- **What I learned:** A job that runs while I am away is only safe when the brief can stand alone, the limits are truly locked and tested, and a person checks every amount, stage and signature before anything is released.
- **What was hard and how I got past it:** Keeping nine statements and twelve draft items straight was hard, especially the disputed invoice, the 5-day invoice and the unconfirmed payment; I got past it by checking every row against `figures.csv` and policy 5.1 and writing every correction in `morning-check.md`.
- **What I will learn next on my own:** How to share one AI Worker safely with a whole team — who can cause a send, what a skill is allowed to do, and how to test and approve it (Step 08).
