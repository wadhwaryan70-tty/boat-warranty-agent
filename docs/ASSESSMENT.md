# Marking lines and deliverables

Evidence is filled only with a test ID, execution ID, file or link we have checked. Empty means missing.

Source order when they disagree: Exam Guidelines, then case study, then Assessment Brief.

## Case study rubric (page 35)
| # | Line | Points | Evidence |
|---|---|---|---|
| C1 | Working agent: link opens, call completes | 25 | 206e9ce4 (web call); https://wadhwaryan70-tty.github.io/boat-warranty-deck/call.html |
| C2 | Tool calls: right tool, right params, action only after a clear yes | 20 | 206e9ce4, 98c82ac7; tests/test_log.md |
| C3 | Conversation quality and edge cases | 15 | a8a27d51; X17 3ede82d9. Interruptions: MISSING |
| C4 | Latency and reliability (slow and error cases) | 10 | docs/ONE_PAGER.md; T12 ef194a51; T13 76b23f76. Fallbacks never triggered |
| C5 | Pitch: problem, why voice, business case | 20 | https://wadhwaryan70-tty.github.io/boat-warranty-deck/ |
| C6 | Proof, risks and pilot plan | 10 | tests/test_log.md; slides 7, 9, 10 |

## Assessment Brief rubric
| # | Line | Points | Evidence |
|---|---|---|---|
| B1 | Working agent: main task end to end in a live call | 25 | 206e9ce4 |
| B2 | Conversation quality: short turns, natural speech, interruptions, tone | 15 | a8a27d51. Interruptions: MISSING |
| B3 | Tool calls and integrations: correct calls, error handling, data saved | 15 | 206e9ce4; docs/API_RESULTS.md |
| B4 | Latency and reliability: fast, no silence, fallbacks when a provider fails | 10 | docs/ONE_PAGER.md. Fallback never triggered |
| B5 | Edge cases and safety: off topic, compliance, no invented facts, transfer | 10 | X11 a8a27d51; X04, X05 5a8f8822. Phone transfer: MISSING |
| B6 | Architecture, code, components map: diagram, clean repo, simple setup | 10 | README.md, docs/component-map.png |
| B7 | Testing and metrics: test cases, simulated calls, pass rates | 10 | 30 of 35, tests/test_log.md |
| B8 | Business understanding: ROI estimate, buyer, fit | 5 | Slide 8; docs/ONE_PAGER.md |

## Submit by 2:00 PM (Exam Guidelines page 2)
| # | Item | Evidence |
|---|---|---|
| S1 | Use case | boAt warranty replacement voice agent |
| S2 | Bolna Agent ID | 30683208-d9d4-43f5-a71c-13f5b9c1bd62 |
| S3 | Bolna API key, pasted only in the submission form (case study: 30-day expiry) | Aryan pastes this in the form |
| S4 | Web-call or test phone link, opened in a private window | https://wadhwaryan70-tty.github.io/boat-warranty-deck/call.html (206e9ce4). Private window: MISSING |
| S5 | Pitch deck link | https://wadhwaryan70-tty.github.io/boat-warranty-deck/ |
| S6 | Eval set | https://wadhwaryan70-tty.github.io/boat-warranty-deck/eval-set.html |
| S7 | Public GitHub repo link | https://github.com/wadhwaryan70-tty/boat-warranty-agent |
| S8 | One pager: folder with prompt, tool JSON and test log | https://github.com/wadhwaryan70-tty/boat-warranty-agent/tree/main/one-pager |
| S9 | Claude conversation history link | MISSING |
| S10 | Full name, section, roll number (case study page 36) | MISSING (roll number) |

Before going out to test: pitch deck and eval set submitted (Exam Guidelines page 1).

## Pitch deck, 10 slides, maximum 12 (case study pages 33 and 34)
| # | Slide | Evidence |
|---|---|---|
| D1 | Title: company, use case, name, section | slide 1 |
| D2 | Problem: who calls, why, how many, cost today (sourced or "estimate") | slide 2 |
| D3 | Why voice AI, why now | slide 3 |
| D4 | Live demo: web-call link and a 60-second recording | slide 4: link yes, 60-second recording MISSING (206e9ce4 needs login) |
| D5 | Call flow: happy path and 3 edge cases, one diagram | slide 5 |
| D6 | Under the hood: STT, LLM, TTS, tools, API, handoff | slide 6 |
| D7 | Proof: 10+ test calls with pass or fail, latency median and worst | slide 7 |
| D8 | Business case: cost per call vs a human, monthly saving, payback | slide 8 |
| D9 | Risks and guardrails: top 3 and how each is prevented | slide 9 |
| D10 | Pilot and ask: 4 weeks, metric, go or no-go rule, the ask | slide 10 |

## Assessment Brief extras
| # | Item | Evidence |
|---|---|---|
| A1 | 2 or more custom-function tools, each with a filler line and a failure line | agent/tools/*.json; failure line in agent/prompt.md |
| A2 | One action outside the call through a notify endpoint (not documented in the case study, asked the examiner) | MISSING: no notify endpoint in the case study |
| A3 | Human transfer with Bolna Transfer Call | agent/tools/transfer_call.json; never run on a phone: MISSING |
| A4 | README with prompt, tool JSON, architecture diagram and test log | README.md |
| A5 | One-page note: latency per turn (median, worst), cost per call, business case | docs/ONE_PAGER.md |
| A6 | 10 or more test calls or chats, pass or fail each | tests/test_log.md |

## Grader questions to have answers for
| # | Question | Evidence |
|---|---|---|
| Q1 | Why this stack? What changes at 10,000 calls a day? | MISSING: Aryan's answer (docs/GRADER_QA.md) |
| Q2 | Latency of each hop. What if the LLM or STT provider goes down? How is invention stopped? | MISSING: Aryan's answer |
| Q3 | How do you know the agent is good? What did not work? | MISSING: Aryan's answer |
| Q4 | Who is the buyer? Cost of one call? What does the client save? | MISSING: Aryan's answer |

## Case study test plan (pages 27 to 29)
13 calls, tracked in tests/test_log.md.
