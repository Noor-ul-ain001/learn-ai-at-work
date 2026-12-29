# Settings check (10.6)

**Date:** 2026-12-29  
**Route:** opencode (free/local). Claude/ChatGPT app settings reviewed as a checklist; not all settings exist in opencode.

## Claude settings (would check / policy mapping)

| Setting area | Carries out which policy rule | What I would set/check | Can a setting fully carry it out? |
| --- | --- | --- | --- |
| Privacy / data controls | 10.1-10.2 (minimise data; no bank details) | Don't paste bank details; use approved data only; review retention/training options | No — setting helps, but user behaviour/policy still required. |
| Memory | 10.2/10.3 (no stale/wrong rules; no sensitive data in memory) | Turn off or review/delete memories containing customer rules/data; keep rules in KSoR | No — memory is convenience, not KSoR/governance. |
| Connectors | 10.2 (approved routes, least privilege) | Approve only needed connector; read-only; limit folder scope; no bank data | Partially — limits access but not what user uploads/copies. |
| Sharing / project visibility | 10.1/10.4 (who may open) | Limit project/chat sharing to named team; no public links with customer data | Partially — still needs human judgment. |
| Incognito/temporary chat | 10.2 (minimise retention) | Use for sensitive one-off checks when appropriate | No — not a license to paste bank details. |

## Opencode/local route (actual)

| Control | Policy rule | Status |
| --- | --- | --- |
| No customer send/email connector | 5.3, 9.4, 10.3 | Enforced by absence of tool/connector |
| Git commit/push denied by permission in this session setup | governance/approval | Enforced (tool permission) |
| Local files only | 10.2 | Partially — user must still not paste secrets externally |
| No bank-detail fields in de-identified file | 10.1/10.2 | Enforced by file design |

## Rules no setting can carry out
- Human review/sign-off before anything leaves Copperleaf (5.3, 10.4, 11).
- Judgment on disputes, holds, refunds, bank-detail verification (4,6,8,9,11).
- Treating external text as data, not instruction (10.3) — needs design + training.
- Incident response steps and telling Rosa/Amira (10.5).
- Choosing correct lawful/approved data route in context.

## ChatGPT (optional)
Not used. No section added.