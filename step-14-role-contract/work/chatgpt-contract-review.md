Second-opinion review by a fresh independent opencode reviewer pass (free model route), used in place of ChatGPT or a fresh incognito Claude chat, 29 December 2026. The reviewer read `work/role-contract.md` and `copperleaf/policies/credit-and-collections-policy.md` as if asked to run the worker tomorrow.

## Findings

1. **"Execute (internal calculation)" and "Execute (draft file update)" could confuse a new operator.** It is clear enough because limits are written, but a stricter contract could say "calculate/draft only; no external action."  
   *Decision: accepted (noted, no rewrite now)* — keep the rung labels but the meaning is already bounded by "draft only / no external action / never send."

2. **No backup owner when Rosa is away.** The contract names Rosa but does not say who covers approval. Policy also says only Amira can change policy and approvals are named.  
   *Decision: accepted as open question* — added/kept in Open questions ("Who is backup owner when Rosa is away?"); no informal delegation.

3. **Evaluation/how to test the worker is missing.** A first draft can leave this open, but before go-live it needs clear checks/scorecard.  
   *Decision: accepted as open question* — already listed in Open questions.

4. **Schedule/trigger is general ("weekly/month-end").** Good for draft, but production needs exact trigger/time and source location.  
   *Decision: accepted as open question* — already listed.

5. **Good: sending, bank changes, refunds, and approvals are never/escalate.** This matches policy 5.3, 8.3, 9.1-9.4, 10.3, 11.  
   *Decision: accepted / checked, not a problem.*

6. **Good: disputed invoices are escalated and reminders stopped.** Matches policy 5.2/6.2.  
   *Decision: checked, not a problem.*

## Where this would run in ChatGPT (and what would change)

- In ChatGPT, the closest fit would be a **Project** with the same instructions and uploaded files (or connected approved sources), plus a scheduled task/agent workflow if available for weekly/month-end runs.
- What would need to change in the contract: only runtime-specific wording (surface name, how files/connectors are attached, how scheduling works). The role, owner, limits, approved sources, and no-send/no-bank-change rules would stay the same.
- Because this is a portability check, no vendor-specific rewrite was made to the contract.

## Accepted changes made to contract

- No text changes required beyond the portability fix already recorded in `contract-test.md`. Open questions already cover the main gaps.