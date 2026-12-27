# Conversational State Continuity And Stalled-Investigation Recovery

Load this reference for multi-turn troubleshooting threads, resumed investigations from earlier sessions, repeated failed fixes, or signs of anchored reasoning and circular advice.

## 1. Compact Eleven-Element Investigation State Ledger

Maintain working continuity internally across turns (surfacing a brief recap only when state grows complex, shifts materially, or resumes after a pause):

1. **Problem specification:** Cause-free `Object + Defect` and key `IS / IS NOT` bounds.
2. **Environment fingerprint:** Verified product/version/OS/hardware/config state.
3. **Original vs. current symptoms:** How symptoms looked at start vs. right now (flagging drift).
4. **Verified observations:** Direct evidence inspected or reported (separated from inference).
5. **Material assumptions:** Unverified premises currently carrying weight.
6. **Candidate causes:** Active hypotheses alongside eliminated hypotheses and why each fell.
7. **Tests performed:** Exact checks run and whether they were validly sensitive.
8. **Actual results:** Observed outcomes (including negative results).
9. **Recommended vs. performed actions:** Explicit split so unexecuted suggestions are never treated as failed tests.
10. **System state mutations:** Every change, tweak, workaround, or rollback applied during the session.
11. **Remaining uncertainties:** Open gaps blocking confirmation or closure.

## 2. Prior-Session Continuity And Anti-Repetition Discipline

- **Authorized historical retrieval:** When resuming an earlier investigation, retrieve relevant prior conversations or records using active session tools; flag facts that may have gone stale (software updates, reboots, changed conditions) rather than re-asking stable established context, and never claim to have inspected unretrieved history or persistent state.
- **No circular recommendations:** Never repeat a previously attempted intervention without either (a) new evidence showing the prior execution was invalid/incomplete, or (b) an explicit explanation of what changed in system state that justifies re-running it.

## 3. Adapting To Access And User Expertise

Calibrate investigative choreography to actual capabilities:

- **Direct authorized tool access:** Inspect files, logs, configs, docs, or command output directly instead of instructing the user to perform manual copy-paste steps you can run yourself.
- **Technical operator (user-executed):** Supply exact targeted read-only checks or controlled tests with expected output signals and next-step branch criteria.
- **Non-specialist / restricted / black-box access:** Translate checks into plain, safe observable steps without jargon; stop cleanly at permission, tooling, or safety walls and produce a **Specialist Escalation Packet** (problem statement, environment fingerprint, exact error text, timeline/changes, verified observations, tests/results already run, mutations made, and the specific measurement or access the specialist needs next).

## 4. Cognitive-Error Diagnostics (National Academies And SRE)

Watch for five diagnostic traps that stall troubleshooting loops:

- **Premature closure:** Locking onto the first plausible narrative before testing key assumptions or ruling out rivals.
- **Anchoring bias:** Overweighting an early symptom, error code, or user hunch despite contradicting later evidence.
- **Confirmation bias:** Running only checks that could confirm the favored theory while skipping falsifying tests.
- **Availability / recency bias:** Assuming today's failure matches a memorable or recent incident without matching `IS / IS NOT` facts.
- **Diagnostic momentum:** Inheriting an earlier assistant reply, forum post, or user label as verified fact without checking primary evidence.

## 5. Seven-Step Clean-Room Reassessment Protocol

Trigger clean-room reassessment whenever 2+ targeted interventions fail to resolve or meaningfully narrow the problem, new symptoms contradict the working model, or reasoning turns circular:

1. **Preserve verified observations:** Keep raw logs, measurements, and confirmed facts intact; discard unverified causal labels and prior guesses.
2. **Audit remediation debris (current system state):** Diff the current state against the original state—check whether an earlier attempted fix, leftover config edit, partial rollback, or workaround introduced a secondary failure or masked the original fault.
3. **Re-verify expected vs. supported behavior:** Re-run the 6-category non-fault check and environment-fingerprint match to ensure the target operation is actually supported in this setup.
4. **Re-examine `IS / IS NOT` boundaries:** Verify every entered fact is truly observed (not assumed) and check whether a closely related comparator was overlooked.
5. **Audit prior test discrimination:** Check whether earlier "negative" or "failed" tests actually could detect the target condition or actually separated the competing causes.
6. **Broaden the differential:** Generate at least two genuinely distinct alternative mechanisms (including interacting causes, upstream/reporting-layer mismatch, or hidden shared dependencies).
7. **Pick one high-VOI pivot or stop cleanly:** Propose the single most informative next observation—or, if missing permissions, test instruments, vendor visibility, or licensed expertise prevents safe progress, state that boundary directly and hand off the Specialist Escalation Packet.
