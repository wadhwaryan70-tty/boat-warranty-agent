# One page: latency, cost, business case

## Latency per turn
From three real calls: one phone (28936d28, first version) and two web (206e9ce4, a8a27d51, v5). Measured from the final transcript of the caller's words to Bolna's next audio request; the wait to decide the caller has stopped is not included.

| | Median | Worst |
|---|---|---|
| First words (28 turns) | 0.64 s | 3.27 s |
| Answer that needed a tool (12 turns) | 4.5 s | 9.9 s |

Tools took about 0.55 s and the LLM 0.6 to 1.1 s. Our reading is that most of the rest is the filler line playing before the call starts; Bolna has not confirmed this. No latency change has been tried.

## Cost per call
Three calls of 92, 226 and 118 seconds cost 12, 22 and 11 US cents (Bolna's charge), about 6 cents a minute. The business case below uses 7.8 cents a minute from the first call, so it leans cautious. Human cost per call is an estimate, below.

## Business case (estimates, per 10,000 calls a month)
| | Bad | Base | Good |
|---|---|---|---|
| Human cost per call | ₹17 | ₹35 | ₹60 |
| AI minutes per call | 4 | 2.5 | 1.5 |
| Monthly saving | loses ₹1.9 lakh | ₹30,000 | ₹2.5 lakh |
| Payback | never | 10 months | 1 month |

Saving = 10,000 x 60% completed by AI x human cost, minus the AI cost of all calls. Break-even is about 2.9 minutes per call at base staff cost. Inputs and sources: [SOURCES.md](SOURCES.md).

Buyer: boAt's head of customer support. Ask: a four-week pilot (internal test, then 5%, 15%, 25% of warranty calls).
