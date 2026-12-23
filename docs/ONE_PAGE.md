# One page: latency, cost, business case

## Latency per turn
From one phone call (execution 28936d28-8083-4d70-bdae-0dbe447e3982, first version). Measured from the final transcript of the caller's words to Bolna's log of the agent's audio; the wait to decide the caller has stopped is not included.

| | Median | Worst |
|---|---|---|
| First words | 0.84 s | 1.23 s |
| Answer that needed a tool | 5.2 s | 7.9 s |

Tools took about 0.55 s and the LLM 0.6 to 1.1 s. Our reading is that most of the rest is the filler line playing before the call starts; Bolna has not confirmed this. No latency change has been tried.

## Cost per call
92-second call: 12 US cents (Bolna's charge). That is one call, not an average. Human cost per call is an estimate, below.

## Business case (estimates, per 10,000 calls a month)
| | Bad | Base | Good |
|---|---|---|---|
| Human cost per call | ₹17 | ₹35 | ₹60 |
| AI minutes per call | 4 | 2.5 | 1.5 |
| Monthly saving | loses ₹1.9 lakh | ₹30,000 | ₹2.5 lakh |
| Payback | never | 10 months | 1 month |

Saving = 10,000 x 60% completed by AI x human cost, minus the AI cost of all calls. Break-even is about 2.9 minutes per call at base staff cost. Inputs and sources: [SOURCES.md](SOURCES.md).

Buyer: boAt's head of customer support. Ask: a four-week pilot (internal test, then 5%, 15%, 25% of warranty calls).
