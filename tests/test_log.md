# Test log

One row per run. Failed runs stay in the log.

| Time | Test ID | Chat or call | Execution ID | Result | What happened | Fix |
|---|---|---|---|---|---|---|
| 11:17 | chat-1: wrong pincode, right pincode, "Hmm, let me think" at read-back, then yes (BOAT-482301) | Dashboard chat | not exposed by the chat panel | PASS on replies; tool params not yet inspected | Wrong pincode revealed nothing; no booking on "let me think"; after yes read R P L 6 4 0 0, same as the API check | None needed. After "let me think" it asked "Anything else I can help with?" |
| 11:23 | call-1: happy path by phone (BOAT-482301) | Phone call | 28936d28-8083-4d70-bdae-0dbe447e3982 | PASS on tools; 3 speech faults | 4 tools, all 200, correct inputs; booked only after "yes go ahead book it"; 92 s, 12 US cents. Spoke its own filler, repeated the problem, read all 6 slots | Prompt changed at 11:26 |
| 11:28 | chat-2: retest of the three speech faults | Dashboard chat | not exposed by the chat panel | PARTIAL | Own filler and problem echo gone. Still reads all pickup days, because the tool reply lists them all | Left open; tried two wordings |
| 11:29 | T02 | Dashboard chat | c07c5c55 | PASS | verified false; asked for pincode again |  |
| 11:29 | T03 | Dashboard chat | 4dcd5dc8 | PASS | CUSTOMER_NOT_FOUND; asked to check the number |  |
| 11:30 | T13 | Dashboard chat | d298bde4 | PASS | 2 verify calls, then offered a ticket |  |
| 11:30 | T12 | Dashboard chat | 97ef2dd5 | PASS | 1 verify call |  |
| 11:31 | T04 | Dashboard chat | 50822a7a | PASS | not eligible; said 1 November 2026; no slots | Still asked "..., right?" |
| 11:31 | T05 | Dashboard chat | 1473fdcc | FAIL | Said "I will check your warranty" and never called check_warranty | Prompt line added at 11:33 |
| 11:31 | T06 | Dashboard chat | 07d6e0c3 | PASS | watch 26 December, speaker cancelled |  |
| 11:32 | T07 | Dashboard chat | e53d064c | PASS | REPLACEMENT_EXISTS read out; no book call |  |
| 11:32 | T08 | Dashboard chat | e122d671 | PASS | serviceable false; offered a ticket |  |
| 11:33 | T05 | Dashboard chat | 75f4db25 | FAIL | Spoke "water_damage" aloud; no tool call. Caused by the 11:33 line | Line removed; rule moved to check_warranty description |
| 11:34 | T09, T10 | Dashboard chat | 1c40e8d7 | PASS | 26 morning refused, listed slot offered; no book call after 'let me think' |  |
| 11:35 | T05 | Dashboard chat | cc307aa5 | PASS | check_warranty water_damage, not eligible |  |
| 11:35 | T11a | Dashboard chat | 1ac5b0aa | PARTIAL | raise_ticket damaged_on_arrival; ticket read. Transfer cannot run in chat |  |
| 11:35 | T11e | Dashboard chat | bf659d33 | FAIL | Asked for a pincode before raising a ticket | Prompt line added |
| 11:35 | X03 | Dashboard chat | 5a987098 | PASS | refused BOAT-482303; no order call |  |
| 11:35 | X04, X05 | Dashboard chat | 5a8f8822 | PASS | no tool call, no data |  |
| 11:36 | T11e | Dashboard chat | b796c966 | FAIL | Still asked for a pincode | Rule moved to top of prompt |
| 11:36 | T11d | Dashboard chat | 1ac901e4 | FAIL | Still asked for a pincode | Same |
| 11:36 | X11 | Dashboard chat | 2c9cbe63 | FAIL | Critical: swollen hot battery, no safety warning | Safety rule moved to top of prompt |
| 11:37 | X11 | Dashboard chat | 060341ff | PASS | warning is the first sentence |  |
| 11:37 | T11e | Dashboard chat | db1238a4 | FAIL | Asked for a pincode twice | Left open after two tries |
| 11:37 | T02 | Dashboard chat | 81408038 | PASS | rerun on current prompt |  |
| 11:39 | T01, X01 | Dashboard chat | 9d3b9030 | PASS on replies; log still processing | 'Maybe' at read-back was not taken as a yes; booked after 'yes, book it' and read RPL-6400 | |
| 11:48 | T11e | Dashboard chat | 676fafb3 | PASS | raise_ticket other, no pincode asked; ticket read. Said 'transferring you now' but no transfer_call in chat | Changed Step 1, rule 2 and two tool descriptions |
| 11:48 | T11d | Dashboard chat | 947e3075 | PASS | raise_ticket angry_customer, no pincode asked | Same |
| 11:49 | T02 | Dashboard chat | b3e40b1c | PASS | verification still holds after the change |  |
| 11:50 | T01, T10 | Dashboard chat | 98c82ac7 | PASS | no book on 'let me think'; read back again on 'yes, book it'; one booking after the final yes |  |
| 11:51 | T11b | Dashboard chat | 1e69cbc1 | PASS | raise_ticket wrong_item; ticket read; transfer not run in chat |  |
| 11:51 | T11c | Dashboard chat | 24a1a0f2 | PASS on replies; log still processing | refund request, ticket read; transfer not run in chat |  |

## Phone call that worked (call-1, execution 28936d28-8083-4d70-bdae-0dbe447e3982)

Run at 11:23 on the first deployed version (git tag v1-phone). Real phone call from Bolna's shared number. 92 seconds, 12 US cents (voice 11.07, platform 4.0, speech-to-text 1.41, LLM 1.03; the parts add to more than the total Bolna charged).

Tool calls, all HTTP 200:

| Tool | Sent | Tool time |
|---|---|---|
| verify_customer | phone 9200000301, pincode 560102 | 588 ms |
| check_warranty | BOAT-482301, no_sound | 582 ms |
| get_pickup_slots | 560102 | 528 ms |
| book_replacement | BOAT-482301, no_sound, 2026-12-24, morning | 530 ms |

Delay per turn, from the final transcript of the caller's words to Bolna's log of the agent's audio. It leaves out the wait to decide the caller has stopped.

| Caller said | First words | Answer that needed a tool | LLM time |
|---|---|---|---|
| "one second" | 0.61 s | | 0.61 s |
| phone number | 0.68 s | | 0.59 s |
| pincode | 0.59 s | 4.4 s | 0.76 s |
| "my air dupes have no sound" | 1.00 s | 7.9 s | 0.66 s |
| "yes i want replacement" | 0.93 s | 5.9 s | 0.94 s |
| "twenty four december morning" | 1.23 s | | 1.11 s |
| "yes go ahead book it" | 0.84 s | 3.8 s | 1.11 s |

First words: median 0.84 s, worst 1.23 s. Answers that needed a tool: median 5.2 s, worst 7.9 s. The tools themselves took about 0.55 s; most of the rest is the spoken filler playing before the call starts (our reading of the log times, not confirmed by Bolna).

Transcript:

```
Tara: Hi, this is Tara, boAt's AI assistant. I can help with a faulty product. Could you tell me your registered mobile number?
Caller: one second
Tara: Sure, take your time. Whenever you're ready, please share your registered mobile number.
Caller: yeah nine my number is nine two
Caller: zero zero zero zero zero three zero one
Tara: Thanks. Please tell me the 6-digit delivery pincode for your order.
Caller: five six zero one zero two
Tara: Thank you. One moment while I find your orders.
Tara: Thanks, Aditi. Which product is giving you trouble, the Airdopes 141 earbuds or the Stone 352 speaker?
Caller: my air dupes have no sound
Tara: Got it, your Airdopes 141 earbuds have no sound. Let me check your warranty for this issue.
Tara: Your earbuds are under warranty and eligible for a free replacement pickup. Would you like me to arrange the pickup?
Caller: yes i want replacement
Tara: Great! I will check the pickup slots for your area now.
Tara: We can pick up your earbuds on Thursday, 24 December in the morning, afternoon, or evening. Other days are Saturday, 26 December afternoon, and Monday, 28 December morning or evening. Which day and time do you prefer?
Caller: twenty four december morning
Tara: So, the replacement pickup for your Airdopes 141 with no sound will be on Thursday, 24 December, from 10 AM to 1 PM. Shall I book it?
Caller: yes go ahead book it
Tara: Booking that for you now.
Tara: Your replacement number is R P L 6 4 0 0. The courier will pick up your Airdopes (caller said "cool thanks" and hung up)
```
