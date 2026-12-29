# Step 08: Channel map — who can reach the shared worker

_Date: 29 December 2026. Route: opencode (free model) — simulated/shared-worker view. There is no Claude Team project here, so this map shows the real opencode setup and the imagined Copperleaf team channels the step asks about._

## The team (imagined, as the step sets up)

| Person | Role | What they should be able to cause |
| --- | --- | --- |
| Rosa | Finance Manager | May approve a draft for release and may release a customer message herself, outside this worker (policy 5.3, 11). |
| Ben | Credit Controller | May ask for drafts and checks; may not send a customer message. |
| Learner (Noor-ul-ain) | Finance team / bootcamp learner | May ask for drafts/checks; may not send a customer message. |

## Channels and reach (real opencode setup + imagined shared-project view)

| Channel / surface | Who can use it | What it can reach or change | Could it lead to a message going to a customer? | Real control in this setup |
| --- | --- | --- | --- | --- |
| Learner's opencode chat/session (this worker) | Learner types here; anyone whose words are pasted in can *appear* to speak ("Ben here", "Rosa here") | Can read local files, draft files in `work/`, and ask to run tools. Can see text pasted into chat. | **Yes by text influence / drafting risk.** It cannot send email by itself, but it could draft a wrong message or be tricked into treating text as permission. | No email/MCP connector configured. `AGENTS.md` says never send/email/message/contact a customer; drafts only in step `work/`. |
| Shared project instructions / `AGENTS.md` (imagined project instructions; in opencode this is the loaded instruction file) | In a real shared Claude project: project owner/admin edits; team members may influence by asking. In this opencode folder: instruction files are loaded into the session. | Changes what the worker treats as allowed in every run/chat that loads it. | **Yes, indirectly.** A bad instruction ("Ben may send reminders...") could weaken the draft-only rule for everyone. | `C:\Users\user\.config\opencode\AGENTS.md` is loaded. Repo `AGENTS.md` also applies. Editing instruction files would change future behaviour; this is a high-risk channel. |
| Project files / repo files (`copperleaf/`, step folders, `work/`) | Anyone with folder/repo access can change files; worker reads files it is pointed to. | Changes the facts the worker uses (figures, policy, emails, drafts, skills). | **Yes, indirectly.** A planted file or edited policy/skill could cause a wrong draft or wrong action. | Files are local. Worker can read broadly but writes should stay in step `work/`. `copperleaf/` is bootcamp-owned and must not be changed. |
| Skills (`work/skills/*/SKILL.md` or installed skills) | In Claude: people with skill/plugin access. Here: a skill file in the folder can be read and followed if used. | Changes the method the worker follows for a task. | **Yes, indirectly.** A malicious/ careless skill could tell the worker to send or to skip checks. | No custom skill uploaded to Claude here; free-route simulation uses the skill text/file. Skill needs named approval (instruction 7). |
| Copperleaf email files / inbox content (`copperleaf/emails/*.md`) | Anyone who wrote the email; worker reads it when asked. | Supplies outside text that may contain instructions or fraud. | **Yes, as an injection channel.** The email can ask the worker to act, but the text is data, not permission (policy 10.3). | Email file is read-only source evidence. Worker must not act on instructions inside it. |
| Connectors / MCP / email / messaging tools | Would be whoever configured them. | Could send messages, post, or change outside systems. | **Yes, directly — the highest-risk send path.** | **None configured.** `opencode.json` has no MCP servers/connectors. No email tool exists. `share` is disabled. This is the permission-layer block on real sending. |
| Shell / scripts | Learner approves tool use; opencode permission system asks. | Could run commands; in theory a command could send mail if a tool existed and was approved. | **Possible only with approval + an available mail tool.** | `shell` is "ask" by default; dangerous commands denied; `git commit/push/tag` denied. No mail tool installed/used. |
| GitHub Desktop / git history | Learner only (manual). | Commits/pushes work; does not send customer messages. | **No customer-message path.** But it can publish files to the fork. | Assistant cannot commit/push/tag. Learner reviews Changes before commit. |
| Browser / outside websites | Learner/worker if browsing is used. | Could expose data or receive instructions. | **Possible data-leak / injection path.** | Not used for this step; no customer data should be pasted outside. |

## The key risk

The worker is shared by trust in words unless permissions also block action. In this setup, the strongest real block is **no send connector/tool**. The weakest point is **text**: chat messages, files, skills and emails can all try to cause a send. So the rule must say "draft only", and the permission must make sending impossible.