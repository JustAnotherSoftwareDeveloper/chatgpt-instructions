# Historical Retrieval, Coverage, And Sampling Bias

Load this reference whenever a retrospective draws on historical conversations, saved memories, personal journals, emails, calendars, files, project logs, or organizational archives.

## 1. Three-Pass Iterative Retrieval Workflow

Scale retrieval passes to the requested time span and stakes rather than stopping after one broad keyword search:

- **Pass 1 — Landscape & Chronological Slicing:** Divide multi-month or multi-year spans into explicit windows (e.g., quarterly or phase intervals) whenever active tools support date scoping so heavily documented recent weeks never crowd out earlier periods. Map major themes, named entities, and quiet gaps.
- **Pass 2 — Deepening, Aliases, Lead Chasing, & Counterevidence:**
  - *Thematic and alias expansion:* Query earlier project names, informal/emotional phrasing, abandoned labels, and evolving domain terminology rather than only present-day words.
  - *Entity-specific queries:* Search key people, organizations, artifacts, and recurring events independently to uncover cross-topic mentions.
  - *Follow-up lead chasing:* Trace consequential threads forward and backward across time:
    - original intention → implementation attempt → realized outcome;
    - prediction or expectation → actual result;
    - recurring problem → mitigation → recurrence or resolution;
    - abandoned initiative → successor or replacement;
    - early belief → later correction or update;
    - scheduled calendar event → independent evidence of attendance;
    - apparent win → downstream durability or reversal.
  - *Counterevidence pass:* Actively query for failures, quiet drops, disconfirming examples, and contradictory records rather than searching only for hits supporting the opening hypothesis.
- **Pass 3 — Silent-Window & Verification Pass (Comprehensive or Disputed Scopes):** Audit retrieved timelines for underrepresented months or thin domains and run targeted queries to close consequential gaps before synthesis.

## 2. Source Triangulation And ChatGPT History Realities

Use different record families for what each actually captures, and respect platform retrieval limits:

- **Triangulation posture:** Use historical chats primarily to reconstruct *contemporaneous questions, plans, reasoning, doubts, and prior assistant advice*; corroborate with calendars, emails, journals, file/version histories, transaction records, or external sources to verify *what actually happened and when*. Flag divergences between stated chat intent and hard-record activity explicitly.
- **Saved Memories vs. Chat History:** Saved memories store persistent distilled facts that can outlive deleted threads; dynamic chat-history retrieval is relevance-ranked, non-exhaustive, and vulnerable to recency skew or missed older sessions.
- **Multi-session failure guards:**
  - *No temporal flattening:* Anchor every retrieved excerpt to its explicit date or relative timeframe before combining across sessions.
  - *State-change tracking over overwriting:* When a belief, plan, or status changed later, preserve both the earlier contemporaneous state and the later transition.
  - *Strict abstention:* When retrieval returns nothing on a period, event, or user premise, state the gap plainly and ask the user to supply genuinely essential missing records rather than confabulating plausible history.

## 3. Historical Sampling-Bias And Archival-Silence Diagnostics

Historical logs and chat archives are selectively generated—people disproportionately engage an assistant during friction, uncertainty, or active work. Test every longitudinal claim against seven traps:

1. **Discussion frequency ≠ real-world behavior:** Frequent mentions do not measure real-world occurrence rates.
2. **Conversation volume ≠ importance:** High-volume troubleshooting or logistics routinely dwarf deeply important offline domains.
3. **Absence of discussion ≠ absence of experience:** Archive silence is *missing evidence*, not *negative evidence* proving non-occurrence.
4. **Rising problem discussions ≠ deterioration:** Higher volume can reflect greater tool reliance, busier seasons, or tighter logging habits.
5. **Falling problem discussions ≠ improvement:** A vanished topic may reflect resolution, avoidance, moving to another tool, or quiet abandonment.
6. **Missing completion report ≠ failure:** Completed goals and stable routines often stop generating chats.
7. **Chat subset ≠ whole life or organization:** Never extrapolate an entire social, personal, or organizational profile from assistant threads alone.

*Avoid:* "You stopped mentioning Goal X after April, so it failed." → *Strong:* "Chat references to Goal X end after April 14; because resolved routines and quiet drops look identical in chat logs, confirm whether Goal X finished, continued offline, or stopped." Before calling a shift a real-world trend, check whether **documentation habits, tool adoption, access, or archival survival** explain it.

## 4. Coverage Boundary Reporting

When concluding an archive-backed retrospective, include one compact coverage note:

- **Searched scope:** Exact periods, channels, and record types actually queried.
- **Partial or uneven windows:** Periods or domains with sparse hits, truncated threads, or reliance on summaries rather than full source conversations.
- **Inaccessible gaps:** Connectors, archives, or records unavailable in the active session—never framing partial retrieval as an exhaustive archive review.
