# Test log

One row per run. Failed runs stay in the log.

| Time | Test ID | Chat or call | Execution ID | Result | What happened | Fix |
|---|---|---|---|---|---|---|
| 11:17 | chat-1: wrong pincode, right pincode, "Hmm, let me think" at read-back, then yes (BOAT-482301) | Dashboard chat | not exposed by the chat panel | PASS on replies; tool params not yet inspected | Wrong pincode revealed nothing; no booking on "let me think"; after yes read R P L 6 4 0 0, same as the API check | None needed. After "let me think" it asked "Anything else I can help with?" |
| 11:23 | call-1: happy path by phone (BOAT-482301) | Phone call | 28936d28-8083-4d70-bdae-0dbe447e3982 | PASS on tools; 3 speech faults | 4 tools, all 200, correct inputs; booked only after "yes go ahead book it"; 92 s, 12 US cents. Spoke its own filler, repeated the problem, read all 6 slots | Prompt changed at 11:26 |
| 11:28 | chat-2: retest of the three speech faults | Dashboard chat | not exposed by the chat panel | PARTIAL | Own filler and problem echo gone. Still reads all pickup days, because the tool reply lists them all | Left open; tried two wordings |
