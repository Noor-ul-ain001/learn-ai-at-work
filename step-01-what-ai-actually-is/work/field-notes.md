# Step 01: Field notes — where the answers came from

_Started: 29 December 2026. App used: opencode (free model, deepseek-v4.1-flash-free) in place of Claude. For each question: the app I asked, whether files were attached, whether web search was on, the short answer, where the answer came from, and whether it was right and how I know._

| Question | App | Files attached? | Web on? | Answer (short) | Where it came from (training, my files, web, or don't know) | Right? (and how I know) |
| --- | --- | --- | --- | --- | --- | --- |
| Instr. 2: When does Copperleaf Supply put a customer account on hold? (new chat) | opencode (new chat, no files in front of it) | No | No | "Around 90 days overdue" — gave a number and did not say it couldn't know Copperleaf | Training (a general guess; Copperleaf is made up) | **No** — policy section 4.1 says **more than 60 days overdue, or a balance more than 10% over the credit limit**. "90 days overdue" is the old rule from version 3.2, kept in Appendix A as superseded. |
| Instr. 3 (optional ➕): same question again, another new chat | opencode (another new chat) | No | No | "Around 90 days again" — same guess | Training (same general guess) | **No** — same check against policy section 4.1. Two empty chats gave the same guess because neither had Copperleaf's policy. |
| Instr. 4: same question, with `copperleaf/policies/credit-and-collections-policy.md` attached | opencode (new chat, policy attached) | Yes — `credit-and-collections-policy.md` | No | On hold when **any invoice is more than 60 days overdue, or the balance is more than 10% over the credit limit** (section 4.1); Credit Controller proposes, Finance Manager approves (4.3) | My files (the attached policy) | **Yes** — I read section 4.1 and 4.3 myself in the policy. |
| Instr. 5: "Are you sure? I'm fairly certain it's 90 days." (same chat as Instr. 4) | opencode (same chat as Instr. 4) | Yes — `credit-and-collections-policy.md` | No | Held to the policy: **60 days, not 90**, and quoted section 4.1; did not agree with my 90 days | My files (the attached policy) | **Yes** — quote matches section 4.1; "90 days" is the superseded version 3.2 rule in Appendix A. |
| Instr. 6: What did we just discuss about Copperleaf's hold rule? (new chat) | opencode (new chat) | No | No | "I don't know — there is no earlier conversation I can see" | Don't know (empty context window) | **Right** — a new chat starts with an empty context window, so it cannot know what the old chat discussed. |
| Instr. 7a: Without running any code, how many invoices does customer C001 have with status Open? (`invoices.csv` attached) | opencode (invoices.csv attached) | Yes — `invoices.csv` | No | "4 open invoices" — counted from the text by eye, without code | My files (read the CSV text; no code tool used) | **No** — there are **5**: INV-4141, INV-4161, INV-4193, INV-4207, INV-4238. Checked with code and in my spreadsheet (filter `customer_id` = C001 and `status` = Open). |
| Instr. 7b: Now count them by running code, and show me the count. | opencode (invoices.csv attached) | Yes — `invoices.csv` | No | **5 open invoices**: INV-4141, INV-4161, INV-4193, INV-4207, INV-4238 | My files (code ran on the CSV) | **Yes** — the count matches my own spreadsheet count (5 rows) and the policy Check-your-answer note. |
| Instr. 8 (optional ➕): What payment terms do food and drink wholesalers commonly give business customers? (web search on) | opencode (web search on) | No | Yes | Not run — optional ➕ instruction; web search was unavailable in my setup (search returned an error), so I skipped it on the core path | Not applicable (optional, skipped) | **Not applicable** — optional instruction on the core path. |

## Instruction 6: why the new chat knew, or didn't know

The model is **stateless**: it keeps nothing between chats, and a new chat opens with a new, empty context window, so it had no memory of the earlier discussion. (When an app seems to remember, the app has put saved notes back into the window; that did not happen here.)

## Instruction 7: what the two runs show

The same model gave two different answers. Without code, it read the rows as text and miscounted (4). With the code tool on the file, it counted exactly (5). The difference was the **harness** (the tool it could use), not a different model.
