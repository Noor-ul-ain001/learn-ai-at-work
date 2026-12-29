# Step 20: Memory and sources

## Route note
Opencode free route (no Claude Desktop "Settings > Your Claude > Memory" UI, no ChatGPT used). Memory review below is recorded honestly for this route.

## Instruction 7 — Memory review (Claude)

**What I checked (simulated on this route):** On Claude, I would open **Settings > Your Claude > Memory** and review saved memories about Copperleaf.

**What I found / action (route-appropriate):** In this opencode workspace there is no persistent app memory storing Copperleaf rules. I confirmed no Copperleaf policy rule is stored as "memory" in project files except the approved KSoR concepts. 
- If a memory said "Copperleaf payment terms are 45 days" or any other rule: **delete it** (rule belongs in KSoR, not memory).
- If a memory contained wrong/stale customer detail: **edit/delete it**.
- **Result:** No Copperleaf rule lives in memory. Rules live only in `work/ksor/` approved concepts.

**Incognito test (simulated):** In an incognito chat with no memory/project knowledge, asking "What are Copperleaf's payment terms?" should not produce a trusted Copperleaf-specific answer. Correct behaviour: it may guess or say it doesn't know; it should not be treated as policy. Real answer comes from KSoR (`payment-terms.md` v1, 30 days).

## Instruction 7a — Connect, don't upload (simulated)

No Claude connector UI in opencode. Simulated plan:

| Item | Record |
| --- | --- |
| Setup | Put five stable concepts in a Google Drive folder `copperleaf-bootcamp/ksor/`. Create project `Copperleaf Receivables Worker (connected)` and connect that folder (read-only). |
| Upload project | `Copperleaf Receivables Worker` — uses uploaded copies of the five stable concepts (a snapshot). |
| Connected project | `Copperleaf Receivables Worker (connected)` — reads the folder via connector (current file). |
| Test question | "What are Copperleaf's payment terms?" — should answer 30 days, cite payment-terms concept. |
| When better | **Connector** is better when policy changes often: one approved file updated once, project reads current version. **Upload** is fine for a fixed snapshot/training exercise but can go stale if source changes and upload is not refreshed. |
| Permission | Read only; create/edit/share/delete blocked. Connector reaches only allowed folder. |
| Status | **Simulated** (no connector added on opencode route). |

## ChatGPT (optional) — skipped
Not done. No extra points.