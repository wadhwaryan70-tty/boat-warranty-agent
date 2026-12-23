# boAt warranty replacement voice agent

An inbound Bolna agent for a Mesa School case study. It verifies the caller by mobile number and delivery pincode, checks the warranty, books a free pickup, or raises a ticket for a specialist. Mock API and mock data. Not affiliated with or endorsed by boAt.

Status: setup. The agent is not deployed yet.

## Files
| Path | What it holds |
|---|---|
| agent/prompt.md | System prompt |
| agent/config.json | Agent settings sent to Bolna |
| agent/tools/ | One JSON per tool |
| scripts/api_check.py | Calls the sandbox and saves replies |
| scripts/deploy_agent.py | Creates or updates the agent |
| scripts/get_calls.py | Pulls recent calls |
| docs/api-samples/ | Real replies, no key |
| docs/ASSESSMENT.md | Marking lines and evidence |
| docs/DECISIONS.md | Decisions with times |
| tests/ | Eval set and test log |

## Run
Copy `.env.example` to `.env` and fill it. Needs Python 3.9 or later, no packages.

```
python3 scripts/api_check.py --no-post
python3 scripts/deploy_agent.py
python3 scripts/get_calls.py
```

## Known limit
The sandbox answers order and warranty lookups with only an order ID. The rule "verify first" is held by the prompt, not by the API.
