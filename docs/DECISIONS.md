# Decisions log (times in IST, 23 December 2026)

| Time | Decision or finding | Why | What we lose |
|---|---|---|---|
| 10:46 | Project lives in ~/boat-warranty-agent | Aryan asked for it there | Nothing |
| 10:50 | MESA_API_KEY stays in .env; tool JSON uses ${MESA_API_KEY} | Repo must be public and hold no key | The repo's tool JSON cannot be pasted into Bolna as is |
| 10:50 | Test POSTs run against the mock API | Needed to learn whether bookings are saved | Test tickets exist on the sandbox |
| 10:50 | Bookings are not saved: BOAT-482308 booked twice, both returned created true with the same number | docs/api-samples/book_probe_482308_*.json | The API will not stop a second booking in a later turn or call. Only the prompt does |
| 10:50 | /orders and /warranty answer with only an order ID and the class key | docs/api-samples/order_482301.json, warranty_482301_no_sound.json | "Verify first" is held by the prompt alone |
| 10:53 | CLAUDE.md and PROMPTS.md go into the public repo | Aryan: "Include them" | Anyone can read the working rules and prompts |
| 11:15 | LLM: gpt-4.1-mini at 0.2. Other option: gpt-5.4-mini | Takes a low temperature; on Bolna's preferred list | gpt-5.4-mini is what Bolna's docs suggest; not compared |
| 11:15 | STT: Deepgram nova-3. Other option: Sarvam saaras (now the fallback) | Takes our keywords (boAt, Airdopes, pincode) | Sarvam may hear Indian accents better; not yet measured |
| 11:15 | TTS: ElevenLabs flash v2.5, voice Tara. Other option: Sarvam bulbul v3 Ritu (now the fallback) | Docs call flash the fastest; Indian voice in this account | Digit clarity not yet measured |
| 11:15 | Prompt change: an API reply with a message is an answer, not a failure | REPLACEMENT_EXISTS and others arrive as 409 with an error field | About 45 more words in every turn |
| 11:16 | First deploy refused: transfer_call had no parameters field. Added an empty one and it saved | Bolna requires it, though the tool takes no inputs | Nothing |
| 11:16 | Version 1 deployed. No call or chat tested yet | Bolna documents no chat API; the dashboard chat needs Aryan's login | Behaviour is unproven until the first call |
| 11:26 | Prompt: no talking before a tool call, no "Great", offer one pickup day, explain tool replies briefly (about 30 more words) | First phone call 28936d28: own filler before 2 of 4 tools, repeated the problem, read all 6 slots | Slightly more delay per turn; a caller must ask to hear other days |
