# Two locks

| Rule | Prompt lock | API lock | Held by | Proof |
|---|---|---|---|---|
| Verify before sharing | yes | no | PROMPT | 2896f730; docs/api-samples/order_482301.json answers with only an order ID |
| Only this caller's orders | yes | no | PROMPT | 5ebead6b |
| Eligible only | yes | 409 NOT_ELIGIBLE | BOTH | docs/api-samples/book_482302.json |
| Listed slots only | yes | 409 SLOT_NOT_AVAILABLE | BOTH | docs/api-samples/book_482301_26_morning.json |
| No second replacement | yes | only for orders already open | PROMPT for new bookings | 206e9ce4; book_probe_482308_*.json shows bookings are not saved |
| Clear yes before booking | yes | no | PROMPT | 736e74df, 839a68b3 |
| No invented IDs | yes | IDs come only from API replies | PROMPT | 206e9ce4 |
| Human handoff | yes | ticket endpoint | PROMPT | T11 chats; phone transfer never run |
| No repeat of a failed write | yes | no | PROMPT | not tested: no booking failure was produced on a call |

Known limit: the order and warranty endpoints need no proof of verification. Production fix: a short-lived token issued at verification, and booking in two steps (hold, then confirm).
