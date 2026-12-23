# boAt warranty replacement agent: one page

**What it does.** A caller with a faulty boAt product gives a mobile number and delivery pincode. Tara checks the warranty, offers pickup slots the system returns, reads the booking back and books after a clear yes. Damaged on arrival, wrong item, refund, anger or "give me a human" raises a ticket for a specialist. Student prototype on mock data.

## Latency per turn
Sample: 3 real calls (28936d28 phone, 206e9ce4 and a8a27d51 web), 28 caller turns. From the final transcript of the caller's words to Bolna's next audio request. The wait to decide the caller has stopped is not included.

| | Turns | Median | Worst |
|---|---|---|---|
| First words | 28 | 0.64 s | 3.27 s |
| Answer that needed a tool | 12 | 4.5 s | 9.9 s |

Both worst cases are from 206e9ce4. Tools took about 0.55 s and the model 0.5 to 2.4 s.

## Cost and length
3 calls of 92, 226 and 118 seconds (average 145 s) cost 12, 22 and 11 US cents: 45 cents in all, 15 cents (about ₹14 at ₹92) a call, 6.2 cents a minute.

## Business case (estimates, per 10,000 calls a month)
| | Bad | Base | Good |
|---|---|---|---|
| Human cost per call | ₹17 | ₹35 | ₹60 |
| AI minutes and cost per call | 4, ₹23 | 2.5, ₹14 | 1.5, ₹9 |
| Monthly saving | loses ₹1.3 lakh | ₹68,000 | ₹2.7 lakh |
| Payback | never | 5 months | 1 month |

Saving = 10,000 x 60% completed by AI x human cost, minus the AI cost of all calls. Break-even: about 3.7 minutes a call. Human cost, call volume, setup cost and the 60% are estimates: [SOURCES.md](../docs/SOURCES.md).

## Pass rate
30 of 35 test cases (86%), below the 90% gate. 12 of 13 case-study tests. Most ran as text chat on version v2.

## One failure we fixed
Asked to change the day after booking, Tara booked a second replacement (R P L 6400, then 4856). One booking per order is now in the prompt and the tool description. It held in chat (ae16c3e3) and on a real call (206e9ce4).

## Known limits
The phone transfer has never run. "Verify first" and "clear yes" are held by the prompt only. The sandbox does not save bookings.

## What is next
A token issued at verification, two-step booking on the server, the transfer test, then a four-week pilot: internal, 5%, 15%, 25% of warranty calls.
