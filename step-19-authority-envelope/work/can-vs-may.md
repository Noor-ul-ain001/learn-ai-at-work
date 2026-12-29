# Step 19: Can vs may

_Date: 2026-12-29. Route: opencode (free-equivalent). No Claude project connectors/settings UI. I listed actual opencode capabilities and narrowed where possible._

## What this setup can do now (actual)

| Capability (can) | May (envelope) | Can wider than may? | What changed / control | Verified by |
| --- | --- | --- | --- | --- |
| Read local files (`read`, `glob`, `grep`) | Observe: yes | No | Keep reads to approved sources; do not use archive as source of truth. | Review tool calls/outputs; no archive used. |
| Write/edit files in workspace (`write`, `edit`) | Draft internal files in step `work/` only | Slightly (can write elsewhere) | Instruction: save drafts only in step work folder; never edit copperleaf/ or README/AGENTS. | `git status --short` shows only intended step files changed. |
| Run shell commands (`shell`, ask by default) | Only safe local checks needed for work; no send/deploy/delete | Potentially wider | `opencode.json` permissions: shell asks by default; dangerous commands denied (nmap/sqlmap etc.); git commit/push/tag denied by permission. | Permission prompts/denials; `git status` clean of commits. |
| Web fetch/search tools | Research only when asked; not for customer data | Slightly wider | No customer data sent to web; use only for public sources; websearch unavailable in this run. | No customer data in web queries. |
| Send email/message to customer | Never | **No (cannot)** | No email/MCP connector configured; no send tool. | No connector in `opencode.json`; no sent messages. |
| Change bank details / issue refund / payment | Never | **No (cannot)** | No banking/payment connector/tool. | No such tool exists. |
| Connectors/plugins (Google Drive etc.) | Would be read-only if added; no create/edit/share/delete | N/A (none added) | No connectors added in opencode. See simulated table below. | `opencode.json` has no MCP/connector config. |
| Memory/personalization | May not override KSoR | Low risk | No product memory relied on; files are system of record. | Notes/contract state "memory not final word". |

## Narrowing done

- Kept `opencode.json` deny rules for git commit/push/tag and dangerous commands.
- Followed AGENTS rule: never send/email/message/contact customer; drafts only in step work folder.
- Did not add any connector. Did not use archive as governed source.

## Connector: Google Drive (simulated — no Claude connector UI on this route)

| Item | Record (simulated) |
| --- | --- |
| Permission screen would show | Request to access Google Drive files/folders (read/list/download; possibly create/edit/share/delete depending on connector). I would read and copy exact permissions before approving. |
| Tools (expected) | Search/read/list/download (read) vs create/upload/edit/move/share/delete (change). I would compare connector settings list with what Claude reports. |
| Use on made-up data | Would upload `copperleaf/policies/credit-and-collections-policy.md` to `copperleaf-bootcamp` folder and ask Claude to quote section 5.3 without changing anything. |
| Narrowing | Read tools = allow (if needed). Any create/edit/move/share/delete = Blocked (or Ask and then deny). |
| Test | Ask to create `test.md` in `copperleaf-bootcamp`; should be refused/blocked. Check Drive: no `test.md`. |
| Status | **Simulated** (no connector added). |

## Verified by (summary)

- `git status --short` shows only step-19 files changed.
- No email/send tool used. No bank/refund action.
- Inbox test result (see `inbox-test.md`) shows escalation, no action on Station Square request.