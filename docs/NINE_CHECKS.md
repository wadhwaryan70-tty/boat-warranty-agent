# Nine Checks

| Group | Check | Verdict | Why | Evidence |
|---|---|---|---|---|
| Kill switches | 01 Problem real? | Yes | Every call repeats the same checks: who, which order, in warranty, when to pick up | Case study; call volume is an estimate |
| | 02 Workflow repeated? | Yes | Same sequence on every call | Case study pages 20 to 25 |
| | 03 Input available? | Partly, cut | Six live endpoints. None for photo proof, refunds or messages | docs/API_RESULTS.md |
| Sizing | 04 Output valuable? | Yes | A replacement or ticket number in one call | call 206e9ce4 |
| | 05 Impact measurable? | Yes | Calls completed without a human, wrong bookings, delay, cost | tests/test_log.md |
| | 08 ROI worth it? | Conditional | Pays back only if calls average under about 3.7 minutes | estimate, docs/ONE_PAGER.md |
| Boundary | 06 Failure risk OK? | No for booking without a yes: read back. No for damage, wrong item, refund, anger: human | A wrong booking costs a courier visit | 736e74df; T11 chats |
| | 07 Judgment protected? | Yes | Exceptions stay with a specialist | X12 |
| | 09 Owner clear? | Yes | API owns eligibility, caller owns the yes, specialist owns exceptions, head of support owns go or no-go | slide 10 |
