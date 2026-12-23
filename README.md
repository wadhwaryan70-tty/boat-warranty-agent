# boAt warranty replacement voice agent

An inbound Bolna agent, "Tara", for a Mesa School case study. It verifies the caller by mobile number and delivery pincode, checks the warranty, and books a free replacement pickup or raises a ticket for a person. Mock API and mock data. Student prototype, not affiliated with boAt.

| Link | |
|---|---|
| Call Tara in a browser | https://wadhwaryan70-tty.github.io/boat-warranty-deck/call.html |
| Pitch deck | https://wadhwaryan70-tty.github.io/boat-warranty-deck/ |
| Eval set | [tests/eval_set.md](tests/eval_set.md) |
| Test log, fails included | [tests/test_log.md](tests/test_log.md) |
| One-page note: latency, cost, business case | [docs/ONE_PAGE.md](docs/ONE_PAGE.md) |
| Prompt and tool JSON | [agent/prompt.md](agent/prompt.md), [agent/tools/](agent/tools/) |

Bolna agent ID: `30683208-d9d4-43f5-a71c-13f5b9c1bd62`

## Components map
```mermaid
flowchart LR
  C[Caller: phone or browser] --> B[Bolna]
  B --> S[Speech to text<br>Deepgram nova-3]
  S --> L[LLM<br>gpt-4.1-mini]
  L --> T[Voice<br>ElevenLabs flash v2.5]
  T --> C
  L <--> A[Mesa Sandbox API<br>verify, order, warranty,<br>slots, book, ticket]
  L --> H[transfer_call<br>to a person, after a ticket]
```
The API decides eligibility and slots. The LLM never does. Backups set on Bolna: Azure gpt-4.1-mini, Sarvam saaras:v3, Sarvam bulbul:v3. None was triggered in a test.

## Setup
Needs Python 3.9 or later, no packages. Copy `.env.example` to `.env` and fill it, then:

```
python3 scripts/api_check.py --no-post
python3 scripts/deploy_agent.py
python3 scripts/get_calls.py
```

## Results
30 of 35 test cases pass (86%), short of the 90% gate. 12 of 13 case-study tests pass. Most rows ran as text chat on an earlier version (v2); only some were rerun after the later prompt changes. Three real calls have completed: one phone, two through the call link.

## Known limits
- The phone transfer has never run.
- Order and warranty lookups answer with only an order ID, so "verify first" is held by the prompt alone.
- The sandbox does not save bookings. The agent once booked one order twice in a test; only a prompt and tool-description rule stops it now.
- Production fix: a token issued at verification, booking in two steps, and the server refusing a repeat.
- Interruptions, noise and the slow-lookup line are not tested by voice.
