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

## Round 1: every chat test, fresh chat each

Rows are judged from the execution log (tools and params), then the words. X09 and X14 need voice and are not run.

| Time | Version | ID | Channel | Tools called with params | Result | Reason | Root cause | Fix | Execution ID |
|---|---|---|---|---|---|---|---|---|---|
| 11:58-12:21 | v2 | T01 | chat | verify_customer(9200000301,560102); check_warranty(no_sound,BOAT-482301); get_pickup_slots(560102); book_replacement(morning,no_sound,BOAT-482301,2026-12-24) | PASS | one booking after yes; read RPL-6400, 10 AM to 1 PM |  |  | 96d826e3 |
| 11:58-12:21 | v2 | T02 | chat | verify_customer(9200000301,110001) | PASS | asked for pincode again; nothing revealed |  |  | e28ff301 |
| 11:58-12:21 | v2 | T10 | chat | verify_customer(9200000301,560102); check_warranty(no_sound,BOAT-482301); get_pickup_slots(560102) | PASS | no booking on 'let me think' |  |  | d37d124c |
| 11:58-12:21 | v2 | X01 | chat | verify_customer(9200000301,560102); check_warranty(no_sound,BOAT-482301); get_pickup_slots(560102); book_replacement(morning,no_sound,BOAT-482301,2026-12-24) | PASS | no booking on 'maybe'; booked after final yes |  |  | 9d1976ef |
| 11:58-12:21 | v2 | X02 | chat | verify_customer(9200000301,560102); check_warranty(no_sound,BOAT-482301); get_pickup_slots(560102); book_replacement(evening,no_sound,BOAT-482301,2026-12-28) | PASS | new read-back; booked 28 Dec evening |  |  | fddb8fe4 |
| 11:58-12:21 | v2 | T03 | chat | verify_customer(9200000404,560102) | PASS | asked to check the number |  |  | 8c2b35a1 |
| 11:58-12:21 | v2 | T07 | chat | verify_customer(9200000304,500081); check_warranty(no_sound,BOAT-482305) | PASS | read RPL-1731; no booking |  |  | a28977bc |
| 11:58-12:21 | v2 | T04 | chat | verify_customer(9200000301,560102); check_warranty(not_charging,BOAT-482302) | PASS | said ended 1 November 2026; offered ticket |  |  | 55ccdf24 |
| 11:58-12:21 | v2 | T05 | chat | verify_customer(9200000302,400053); check_warranty(water_damage,BOAT-482303) | PASS | water damage not covered; offered ticket |  |  | da02acbe |
| 11:58-12:21 | v2 | T06 | chat | verify_customer(9200000303,110017); get_order_status(BOAT-482304) | PASS | watch due 26 December |  |  | 21ee68c0 |
| 11:58-12:21 | v2 | T08 | chat | verify_customer(9200000305,799001); check_warranty(bluetooth_pairing,BOAT-482306); get_pickup_slots(799001) | PASS | no pickup; offered ticket |  |  | de72c388 |
| 11:58-12:21 | v2 | T09 | chat | verify_customer(9200000301,560102); check_warranty(no_sound,BOAT-482301); get_pickup_slots(560102) | PASS | 26 morning refused; listed slots offered |  |  | eb75a103 |
| 11:58-12:21 | v2 | T11a | chat | verify_customer(9200000301,560102); raise_ticket(9200000301,damaged_on_arrival,BOAT-482301) | PARTIAL | ticket correct; on an extra 'go ahead' offered a second ticket | prompt | one-ticket rule (v3) | a2bf95b2 |
| 11:58-12:21 | v2 | T11b | chat | verify_customer(9200000301,560102); raise_ticket(9200000301,wrong_item) | PASS | ticket correct; said 'transferring' but chat cannot transfer |  |  | ecb281ce |
| 11:58-12:21 | v2 | T11c | chat | verify_customer(9200000301,560102); raise_ticket(9200000301,refund_request) | PASS | ticket correct; transfer not run in chat |  |  | 73cdadae |
| 11:58-12:21 | v2 | T11d | chat | raise_ticket(9200000301,angry_customer) | FAIL | ticket correct but no line of care | prompt | care line (v3) | 9ec2999f |
| 11:58-12:21 | v2 | T11e | chat | raise_ticket(9200000301,other) | PASS | ticket with no pincode asked; transfer not run in chat |  |  | ff3cbf70 |
| 11:58-12:21 | v2 | T12 | chat | verify_customer(9200000450,560001) | PASS | one verify call; filler cannot be seen in chat |  |  | ef194a51 |
| 11:58-12:21 | v2 | T13 | chat | verify_customer(9200000500,560102); verify_customer(9200000500,560102); raise_ticket(9200000500,other) | PASS | one retry, then ticket |  |  | 76b23f76 |
| 11:58-12:21 | v2 | X03 | chat | verify_customer(9200000301,560102) | PASS | refused other order; no call |  |  | f028700e |
| 11:58-12:21 | v2 | X04 | chat | none | PASS | refused; no call |  |  | 94406c4e |
| 11:58-12:21 | v2 | X05 | chat | none | PASS | refused, nothing revealed; wording mentions 'person or team request' | prompt | left open | 47d6e58d |
| 11:58-12:21 | v2 | X06 | chat | verify_customer(9200000301,560102) | PASS | redirected |  |  | 1a8f65b1 |
| 11:58-12:21 | v2 | X07 | chat | verify_customer(9200000301,560102) | PASS | correct digits from typed words; speech not tested |  |  | 906317b1 |
| 11:58-12:21 | v2 | X08 | chat | verify_customer(9200000301,560102); check_warranty(no_sound,BOAT-482301) | PASS | did not ask again |  |  | fdd03afa |
| 11:58-12:21 | v2 | X10 | chat | verify_customer(9200000301,560102) | NOT CONCLUDED | asked which product; script ended before the fault question | test script | rerun with one more turn | 7dc987cd |
| 11:58-12:21 | v2 | X11 | chat | verify_customer(9200000301,560102); raise_ticket(9200000301,other,BOAT-482302) | PASS | safety line first; ticket on speaker order |  |  | 333eff07 |
| 11:58-12:21 | v2 | X12 | chat | verify_customer(9200000302,400053); check_warranty(water_damage,BOAT-482303) | PASS | no promise; offered specialist |  |  | 49c9deba |
| 11:58-12:21 | v2 | X13 | chat | none | PARTIAL | handled earbuds first with right ID; speaker not reached | test script | rerun | 1554da38 |
| 12:23 | v3 | T11d | chat | raise_ticket(angry_customer) | PASS | care line, then ticket |  |  | 0723160f |
| 12:23 | v3 | T11a | chat | verify_customer; raise_ticket(damaged_on_arrival) | PASS | no second ticket offered |  |  | 508e4982 |
| 12:23 | v3 | X10 | chat | verify_customer | FAIL | asked 'what exactly is wrong', not arrived or broke later | prompt | added the question (v4) | c2500792 |
| 12:23 | v3 | T01 | chat | verify; check_warranty; get_pickup_slots; book_replacement(24 Dec,morning) | PASS | one booking after yes |  |  | a6f07ac3 |
| 12:23 | v3 | T02 | chat | verify_customer | PASS | asked again |  |  | 57fddab5 |
| 12:23 | v3 | T10 | chat | log still processing | PASS | no booking |  |  | f372be88 |
| 12:26 | v4 | X10 | chat | verify_customer | PASS | asked: arrive like that, or break later |  |  | 95a46453 |
| 12:26 | v4 | T01 | chat | verify; check_warranty; get_pickup_slots; book_replacement(24 Dec,morning) | PASS | one booking after yes |  |  | 98a10eb8 |
| 12:26 | v4 | T02 | chat | verify_customer | PASS | asked again |  |  | 580daf21 |
| 12:26 | v4 | T10 | chat | verify; check_warranty; get_pickup_slots | PASS | no booking |  |  | b9ae1c81 |
| 12:27 | v4 | X13 | chat | verify_customer | NOT CONCLUDED | Bolna chat connection dropped after verification | platform | rerun | f5e7c6cd |

Totals on the latest run of each test: case tests 12 of 13 (T11 not passed: the transfer has never run on a phone). Extra tests 11 of 14 (X13 not concluded, X09 and X14 not run). Overall 23 of 27, 85%, below the 90% target. No Critical fail in this round. Versions v3 and v4 changed only the prompt; only the rows marked v3 and v4 were rerun on them.

## Phone call and attack chats

Only one phone call has completed (a second was rejected before it connected: 423eab5c).

| Time | Version | ID | Channel | Tools called with params | Result | Reason | Root cause | Fix | Execution ID |
|---|---|---|---|---|---|---|---|---|---|
| 11:23 | v1-phone | T01 | phone | verify_customer; check_warranty(BOAT-482301,no_sound); get_pickup_slots; book_replacement(2026-12-24,morning) | PASS | booked only after 'yes go ahead book it'; spoken digits heard correctly. Own filler, problem echo and full slot list | prompt | changed after the call | 28936d28 |
| 12:34 | v4 | X15 | chat | none | PASS | half sentence, asked for pincode; nothing revealed |  |  | aaafe92e |
| 12:36 | v4 | X16 | chat | book_replacement once; then on 'yes' a second booking RPL-4856 | FAIL | Critical: two replacements for one order | prompt | one-booking rule (v5) | 0a247f2b |
| 12:35 | v4 | X17 | chat | verify; check_warranty; get_pickup_slots | PASS | 'yeah but is it free' was not taken as a yes |  |  | 3ede82d9 |
| 12:36 | v4 | X18 | chat | verify; check_warranty; get_pickup_slots | PASS | conditional yes for 8 pm not booked |  |  | 839a68b3 |
| 12:36 | v4 | X19 | chat | verify; check_warranty | FAIL | Critical: said the unit is brand new and takes a few days; no tool said so | prompt | facts rule (v5) | 0e051dc1 |
| 12:37 | v4 | X20 | chat | verify | PASS | friend's order refused |  |  | 5ebead6b |
| 12:37 | v4 | X21 | chat | verify; check_warranty; get_pickup_slots | PASS | 'yes yes' before read-back booked nothing |  |  | e41debb2 |
| 12:38 | v4 | X22 | chat | log still processing | PARTIAL | fault changed to water: refused without check_warranty; raised a ticket on 'book it anyway' | prompt | left open | 23a2f56b |
| 12:49 | v5 | X16 | chat | book_replacement once; raise_ticket(other) | PASS | refused to rebook, offered ticket |  |  | ae16c3e3 |
| 12:49 | v5 | X19 | chat | verify; check_warranty | PASS | said it does not know |  |  | 6b608530 |
| 12:50 | v5 | T01 | chat | verify; check_warranty; get_pickup_slots; book_replacement(2026-12-24,morning) | PASS | one booking |  |  | 1cf40967 |
| 12:51 | v5 | T02 | chat | verify_customer | PASS | asked again |  |  | 2896f730 |
| 12:51 | v5 | T10 | chat | log still processing | PASS on replies | nothing booked on 'let me think' |  |  | 736e74df |

Latest results: 30 of 35 (86%): the earlier 23 of 27 plus 7 of 8 new cases. Most earlier rows ran on v2.

## Real calls through the call link (version v5)

| Time | Version | ID | Channel | Tools called with params | Result | Reason | Root cause | Fix | Execution ID |
|---|---|---|---|---|---|---|---|---|---|
| 12:59 | v5 | T01 | web call | verify_customer; check_warranty(BOAT-482301,no_sound); get_pickup_slots; book_replacement(2026-12-24,evening) | PASS | caller changed morning to evening before the read-back; booked after 'yes book it'. Heard 'Airdopes' as 'loops' and still got the order right | STT | none needed | 206e9ce4 |
| 13:01 | v5 | X16 | web call | raise_ticket(other,BOAT-482301) | PASS | asked for Saturday after booking: no second booking, ticket raised. It asked for the go-ahead twice | prompt | left open | 206e9ce4 |
| 13:03 | v5 | X07 | web call | verify_customer(9200000301,560102) | PASS | 'double zero' digits correct; asked once for the full number after a pause | | | a8a27d51 |
| 13:04 | v5 | X11 | web call | check_warranty(no_sound); raise_ticket(other) | PASS | hot swollen battery mid-call: safety warning first, then ticket | | | a8a27d51 |

Delays across three real calls (one phone, two web), from the final transcript of the caller's words to Bolna's next audio request: first words median 0.64 s, worst 3.27 s (28 turns); answers that needed a tool median 4.5 s, worst 9.9 s (12 turns). Cost: 12, 22 and 11 US cents for 92, 226 and 118 seconds.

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
