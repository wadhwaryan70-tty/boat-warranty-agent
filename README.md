# boAt warranty replacement voice agent

**A caller with a faulty boAt product leaves with a pickup slot or a specialist ticket.**

- **Call it:** https://wadhwaryan70-tty.github.io/boat-warranty-deck/call.html
- **Deck:** https://wadhwaryan70-tty.github.io/boat-warranty-deck/
- **Stack:** Bolna · Deepgram nova-3 · gpt-4.1-mini · ElevenLabs flash v2.5 · Mesa Sandbox API
- **Agent ID:** `30683208-d9d4-43f5-a71c-13f5b9c1bd62`

Student prototype, mock data, not affiliated with boAt.

## Nine Checks
| Group | Check | Verdict | Why |
|---|---|---|---|
| Kill switches | 01 Problem real? | Yes | Every call repeats the same checks: who, which order, in warranty, when to pick up. Call volume is an estimate |
| | 02 Workflow repeated? | Yes | Same sequence on every call |
| | 03 Input available? | Partly, cut | Six live endpoints. No endpoint for photo proof, refunds or messages |
| Sizing | 04 Output valuable? | Yes | A replacement or ticket number in one call |
| | 05 Impact measurable? | Yes | Calls completed without a human, wrong bookings, delay, cost |
| | 08 ROI worth it? | Conditional | Pays back only if calls average under about 3.7 minutes (estimate) |
| Boundary | 06 Failure risk OK? | No for booking without a yes: read back. No for damage, wrong item, refund, anger: human | |
| | 07 Judgement protected? | Yes | Exceptions stay with a specialist |
| | 09 Owner clear? | Yes | API owns eligibility, caller owns the yes, head of support owns go or no-go |

## Components Map
![Components Map](docs/component-map.png)

## The Cut
| Expected | Built | Why |
|---|---|---|
| AI handles warranty support | The API decides eligibility; the AI listens, routes and speaks | Judgement stays outside the model |
| Book as fast as possible | Read back and wait for a clear yes | A wrong booking costs a courier visit |
| Solve every complaint | Four cases go to a person with a ticket | No rule covers them |
| Process refunds | Refund ticket only | No refund endpoint |
| Retry when a booking errors | Never repeat a write | It could book twice |
| Many languages | English only | Hindi waits until every case test passes |

## Two locks
| Rule | Prompt | API | Proof |
|---|---|---|---|
| Verify before sharing | yes | **no** | 2896f730; orders answer with only an order ID |
| Only this caller's orders | yes | **no** | 5ebead6b |
| Eligible only | yes | yes, 409 NOT_ELIGIBLE | docs/api-samples/book_482302.json |
| Listed slots only | yes | yes, 409 SLOT_NOT_AVAILABLE | docs/api-samples/book_482301_26_morning.json |
| No second replacement | yes | only for orders already open | 206e9ce4; the sandbox does not save bookings |
| Clear yes before booking | yes | **no** | 736e74df, 839a68b3 |

## Tools
| Tool | When |
|---|---|
| verify_customer | Mobile and pincode, before anything |
| get_order_status | "Where is my order" |
| check_warranty | Once the fault is clear |
| get_pickup_slots | Caller wants the replacement |
| book_replacement | After a clear yes, once |
| raise_ticket | Cases for a person |
| transfer_call | After the ticket, phone only |

## Test results
30 of 35 (86%), below the 90% gate; 12 of 13 case tests. Most ran as text chat on v2; 3 real calls on v1 and v5. Every run, fails included: [tests/test_log.md](tests/test_log.md). Cases: [tests/eval_set.md](tests/eval_set.md).

| Failure | State |
|---|---|
| Booked one order twice | Fixed, held on a real call |
| Said the new unit was "brand new" with no source | Fixed |
| No safety warning for a swollen hot battery | Fixed |
| Asked a caller who wanted a person for a pincode | Fixed |
| Phone transfer (T11) | Never run |
| Fault changes to water mid-call: refused without a warranty check | Open |
| Sometimes reads every pickup day; asks twice before a ticket | Open |

## Latency and cost
3 calls. First words median 0.64 s, worst 3.27 s. After a tool median 4.5 s, worst 9.9 s. About 15 US cents a call. Detail: [docs/ONE_PAGER.md](docs/ONE_PAGER.md).

## Known limits
The sandbox answers order lookups with only an order ID. Production fix: a token issued at verification, booking in two steps, and the server refusing a repeat. Provider backups are configured and were never triggered. Noise and interruptions are untested.

## Setup
1. Python 3.9 or later, no packages.
2. Copy `.env.example` to `.env` and add your keys.
3. `python3 scripts/api_check.py --no-post`
4. `python3 scripts/deploy_agent.py`
5. `python3 scripts/get_calls.py`

## Files
| Path | Holds |
|---|---|
| agent/ | Prompt, settings, seven tool JSON files |
| scripts/ | API check, deploy, call logs, text check |
| tests/ | Eval set, test log, voice test card |
| docs/ | One-pager, [Nine Checks](docs/NINE_CHECKS.md), [The Cut](docs/THE_CUT.md), [Two locks](docs/GUARDRAILS.md), [delay path](docs/latency-path.md), components map, sources, decisions, grader Q&A |
| one-pager/ | Prompt, tool JSON, test log and one-pager in one folder |
| site/ | Source of the deck and call page |
