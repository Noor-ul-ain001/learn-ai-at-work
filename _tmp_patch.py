path='step-20-knowledge-and-state/work/role-contract.md'
t=open(path,encoding='utf-8').read()
t=t.replace('**Status:** Draft 6 \u2014 living document (refined in Step 19).','**Status:** Draft 7 \u2014 living document (refined in Step 20).')
marker='- **KSoR (governed knowledge, knows):**'
idx=t.find(marker)
end=t.find('\n- **Memory (remembers):**')
assert idx!=-1 and end!=-1
new='''- **KSoR (governed knowledge, knows):** Five approved concepts in `step-20-knowledge-and-state/work/ksor/` are the named knowledge sources (owner: Rosa, Finance Manager; approver: Rosa, Finance Manager, 2026-12-29). Source policy: `copperleaf/policies/credit-and-collections-policy.md` v4.0 (effective 2026-03-01, approved by Amira 2026-02-20). If memory/chat/old draft conflicts with KSoR, KSoR wins.
  - `payment-terms.md` (v1, stable)
  - `credit-limits-and-holds.md` (v1, stable)
  - `reminder-schedule.md` (v3, stable; v2 deprecated practice change)
  - `disputes-and-credit-notes.md` (v1, stable)
  - `write-off-approval.md` (v1, stable)'''
t=t[:idx]+new+t[end:]
old2='| 2026-12-29 | Draft 6 | Added Authority Envelope (rungs/escalations) and risky-pair rule, from Step 19. | Rosa (pending) |'
new2=old2 + '\n| 2026-12-29 | Draft 7 | Named five KSoR concepts in work/ksor/ as Knowledge sources (owner/approver named), from Step 20. | Rosa (pending) |'
assert old2 in t
t=t.replace(old2,new2)
open(path,'w',encoding='utf-8').write(t)
print('ok')
