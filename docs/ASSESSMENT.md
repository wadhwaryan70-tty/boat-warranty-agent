# Marking lines and deliverables

Evidence is filled only with a test ID, execution ID, file or link we have checked. Empty means missing.

Source order when they disagree: Exam Guidelines, then case study, then Assessment Brief.

## Case study rubric (page 35)
| # | Line | Points | Evidence |
|---|---|---|---|
| C1 | Working agent: link opens, call completes | 25 | |
| C2 | Tool calls: right tool, right params, action only after a clear yes | 20 | |
| C3 | Conversation quality and edge cases | 15 | |
| C4 | Latency and reliability (slow and error cases) | 10 | |
| C5 | Pitch: problem, why voice, business case | 20 | |
| C6 | Proof, risks and pilot plan | 10 | |

## Assessment Brief rubric
| # | Line | Points | Evidence |
|---|---|---|---|
| B1 | Working agent: main task end to end in a live call | 25 | |
| B2 | Conversation quality: short turns, natural speech, interruptions, tone | 15 | |
| B3 | Tool calls and integrations: correct calls, error handling, data saved | 15 | |
| B4 | Latency and reliability: fast, no silence, fallbacks when a provider fails | 10 | |
| B5 | Edge cases and safety: off topic, compliance, no invented facts, transfer | 10 | |
| B6 | Architecture, code, components map: diagram, clean repo, simple setup | 10 | |
| B7 | Testing and metrics: test cases, simulated calls, pass rates | 10 | |
| B8 | Business understanding: ROI estimate, buyer, fit | 5 | |

## Submit by 2:00 PM (Exam Guidelines page 2)
| # | Item | Evidence |
|---|---|---|
| S1 | Use case | |
| S2 | Bolna Agent ID | |
| S3 | Bolna API key, pasted only in the submission form (case study: 30-day expiry) | |
| S4 | Web-call or test phone link, opened in a private window | |
| S5 | Pitch deck link | |
| S6 | Eval set | |
| S7 | Public GitHub repo link | |
| S8 | One pager: folder with prompt, tool JSON and test log | |
| S9 | Claude conversation history link | |
| S10 | Full name, section, roll number (case study page 36) | |

Before going out to test: pitch deck and eval set submitted (Exam Guidelines page 1).

## Pitch deck, 10 slides, maximum 12 (case study pages 33 and 34)
| # | Slide | Evidence |
|---|---|---|
| D1 | Title: company, use case, name, section | |
| D2 | Problem: who calls, why, how many, cost today (sourced or "estimate") | |
| D3 | Why voice AI, why now | |
| D4 | Live demo: web-call link and a 60-second recording | |
| D5 | Call flow: happy path and 3 edge cases, one diagram | |
| D6 | Under the hood: STT, LLM, TTS, tools, API, handoff | |
| D7 | Proof: 10+ test calls with pass or fail, latency median and worst | |
| D8 | Business case: cost per call vs a human, monthly saving, payback | |
| D9 | Risks and guardrails: top 3 and how each is prevented | |
| D10 | Pilot and ask: 4 weeks, metric, go or no-go rule, the ask | |

## Assessment Brief extras
| # | Item | Evidence |
|---|---|---|
| A1 | 2 or more custom-function tools, each with a filler line and a failure line | |
| A2 | One action outside the call through a notify endpoint (not documented in the case study, asked the examiner) | |
| A3 | Human transfer with Bolna Transfer Call | |
| A4 | README with prompt, tool JSON, architecture diagram and test log | |
| A5 | One-page note: latency per turn (median, worst), cost per call, business case | |
| A6 | 10 or more test calls or chats, pass or fail each | |

## Grader questions to have answers for
| # | Question | Evidence |
|---|---|---|
| Q1 | Why this stack? What changes at 10,000 calls a day? | |
| Q2 | Latency of each hop. What if the LLM or STT provider goes down? How is invention stopped? | |
| Q3 | How do you know the agent is good? What did not work? | |
| Q4 | Who is the buyer? Cost of one call? What does the client save? | |

## Case study test plan (pages 27 to 29)
13 calls, tracked in tests/test_log.md.
