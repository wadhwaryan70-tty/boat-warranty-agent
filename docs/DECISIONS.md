# Decisions log (times in IST, 23 December 2026)

| Time | Decision or finding | Why | What we lose |
|---|---|---|---|
| 10:46 | Project lives in ~/boat-warranty-agent | Aryan asked for it there | Nothing |
| 10:50 | MESA_API_KEY stays in .env; tool JSON uses ${MESA_API_KEY} | Repo must be public and hold no key | The repo's tool JSON cannot be pasted into Bolna as is |
| 10:50 | Test POSTs run against the mock API | Needed to learn whether bookings are saved | Test tickets exist on the sandbox |
| 10:50 | Bookings are not saved: BOAT-482308 booked twice, both returned created true with the same number | docs/api-samples/book_probe_482308_*.json | The API will not stop a second booking in a later turn or call. Only the prompt does |
| 10:50 | /orders and /warranty answer with only an order ID and the class key | docs/api-samples/order_482301.json, warranty_482301_no_sound.json | "Verify first" is held by the prompt alone |
| 10:53 | CLAUDE.md and PROMPTS.md go into the public repo | Aryan: "Include them" | Anyone can read the working rules and prompts |
