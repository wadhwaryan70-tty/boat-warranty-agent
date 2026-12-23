# Case study vs the real sandbox API (checked 23 December 2026, 10:47 IST)

All 34 checks returned the status and fields expected. Replies are in docs/api-samples/.

| # | Case study says or implies | The API does | What the agent must do |
|---|---|---|---|
| 1 | One order gets one replacement | Booking BOAT-482308 twice returned created true and RPL-9104 both times. Bookings are not saved | Never book the same order twice in a call. The API will not stop it |
| 2 | Verify before sharing order details | /orders, /warranty, /replacements and /tickets need only the class key | The prompt is the only lock |
| 3 | 409 SLOT_NOT_AVAILABLE: offer slots from "available" | "available" is grouped by date with a list of slots and no time window. /pickup-slots returns one row per slot | Read the reply's message |
| 4 | 409 NOT_ELIGIBLE: read the message | Also returns reason | Nothing |
| 5 | 404 CUSTOMER_NOT_FOUND | Also returns found false | Nothing |
| 6 | 799001: offer raise_ticket | The message also offers couriering to a service centre | Decide whether the agent may say it |
| 7 | Wrong pincode: ask again | The reply confirms the phone is known by asking for the pincode again | Say only that the details did not match |
| 8 | order_id optional on tickets | Missing, "", "null" and "%(order_id)s" all come back as order_id null | Safe to leave unfilled |
| 9 | Ticket numbers come from the reply | Same inputs gave the same number (TKT-2311) four times | Do not treat a ticket number as unique in tests |
| 10 | Slow phone: about 4.5 s | 4.69 s measured | Filler line before verify |
