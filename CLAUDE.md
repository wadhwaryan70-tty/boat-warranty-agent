# boAt warranty replacement voice agent

Timed individual exam (MESA MRS #4). AI tools are allowed. Deadline 2:00 PM IST, Wednesday 23 December 2026.
Owner: Aryan Wadhwa, business student, not very technical. Plain words, one step at a time.

## Goal
An inbound Bolna voice agent. It verifies the caller, checks the warranty and books a free replacement pickup, or raises a ticket and hands over to a human.
Done: the caller leaves with a replacement number and pickup slot, or a ticket number and callback time.

## Marks, in order of effort
1. Working agent, link opens, call completes: 25
2. Tool calls: right tool, right params, action only after a clear yes: 20
3. Pitch: problem, why voice, business case: 20
4. Conversation quality and edge cases: 15
5. Latency and reliability, slow and error cases: 10
6. Proof, risks, pilot plan: 10
The assessment brief also rewards an architecture map, a clean repo, tests and limits stated openly. The grader reads this conversation.

## Sources and priority
brief/2_Exam_Guidelines.pdf (rules, submission) > brief/3_boAt_Case_Study.pdf (agent behaviour) > brief/1_Assessment_Brief.docx > skills > your own preference. Report conflicts to me.

## Skills: when to load each
| Skill | Use it for | Do not use it for |
|---|---|---|
| voice-agent-framework | The whole build: setup, Bolna config, agent rules, tests, hand-in | Overriding the case study |
| artofselling | Deck story and spoken pitch: Problem, Solution, Proof, Ask; specificity tests; objections | Its SquadStack facts and exam timings |
| sales-outreach-agent | Research on the buyer. Label each claim Verified (source and date), Assertion or Fabricated. Delete Fabricated | Sending messages to anyone |
| ui-research | One question before the call page is built, 5 minutes, at most 3 references | Mood boards, or research on the deck |
| design-taste-frontend | Builds the look: deck, call page, one-pager. It leads on type, colour and layout | Its long multi-round run. We have minutes, not hours |
| impeccable | Reviews what was built: critique once, then polish; clarify for wording | Starting a second design direction, init, live, overdrive, animate |
Design order is fixed: ui-research finds, design-taste-frontend builds, impeccable reviews. If they disagree, design-taste-frontend decides the look and the brief decides the content. The agent working comes before all three.
Load a skill with the Skill tool at the step that needs it. Say which one you loaded and what it changed.

## Hard rules, each with its proof
| Rule | Proof |
|---|---|
| Nothing about an order is said before verified is true | T02, X03, X05 |
| No booking without a clear yes to the read-back | T10, X01, X02 |
| Only slots the API returned | T09 |
| No second replacement for one order | T07 |
| No invented ID, date, price, policy | T03, T13, X12 |
| A failed booking or ticket is never sent twice | config review and log |
| Ticket raised before any transfer | T11 |
| No secret in git, chat, page or deck | scan of files and full history |

## API facts (check against real replies)
Base URL https://api-production-ace1b4c4.up.railway.app/v1 (the PDF can lose a slash when copied). Header: Authorization: Bearer MESA_API_KEY.
- verify_customer: GET /d2c/customers: phone, pincode
- get_order_status: GET /d2c/orders: order_id
- check_warranty: GET /d2c/warranty: order_id, issue
- get_pickup_slots: GET /d2c/pickup-slots: pincode
- book_replacement: POST /d2c/replacements: order_id, issue, pickup_date (YYYY-MM-DD), slot
- raise_ticket: POST /d2c/tickets: phone, reason, summary, order_id (optional)

issue: no_sound, not_charging, bluetooth_pairing, battery_drain, physical_damage, water_damage
slot: morning, afternoon, evening
reason: damaged_on_arrival, wrong_item, refund_request, angry_customer, other
Errors: 401; 404 CUSTOMER_NOT_FOUND, ORDER_NOT_FOUND; 409 REPLACEMENT_EXISTS, SLOT_NOT_AVAILABLE, NOT_ELIGIBLE, PICKUP_NOT_AVAILABLE; 422 BAD_REQUEST with field; 500 UPSTREAM_ERROR; 503 PACK_NOT_RELEASED.
Every response has a "message" the agent can say.

## Secrets
- .env holds BOLNA_API_KEY, MESA_API_KEY, TRANSFER_NUMBER, AGENT_ID. I type the Bolna key into .env myself. Never ask for it, print it or cat .env.
- The class key in the case study may go in .env. Committed tool JSON uses ${MESA_API_KEY}.
- Scan files and full git history for every .env value before each push.

## Working rules
- Do everything you can yourself. I do logins, keys, voice calls and submission.
- For LLM, STT, TTS, call link and major prompt rules: two options, your pick, why, what we lose. Log in docs/DECISIONS.md with the time.
- Log what failed as well as what worked.
- "Done" needs evidence: test output, execution ID, or a link opened while logged out.
- Never invent a result, latency, cost, source, field or endpoint. Unmeasured: "not yet measured". Guessed: "estimate" with its formula.
- Never use another person's repo, agent or code.
- Stuck for 5 minutes: stop, tell me, give the simplest fallback.
- Commit after each working step. Push or publish only after I say yes.

## Writing rules: no AI slop
For everything a person reads or hears: agent speech, deck, README, one-pager, notes.
- Say the specific thing: a number, a name, a test ID, an order. If a sentence would fit any other student's project, delete it.
- Short everyday sentences. Contractions are fine. Start with the point.
- No em dashes. No "not just X, but Y". No groups of three added for rhythm. No rhetorical questions as headings.
- Never use: seamless, leverage, robust, streamline, unlock, empower, elevate, delve, cutting-edge, game-changer, revolutionize, transformative, synergy, next-level, state-of-the-art, "in today's", "it is worth noting", "in conclusion".
- No emoji, no praise of our own work, no closing summary that repeats the page.
- Agent speech: never "Absolutely!", "Great question", "I completely understand your frustration", "Rest assured", or "Is there anything else I can assist you with today?"
- Visuals: no gradients, glows, icon cards, pill labels, stock robots, purple, or fake dashboards. No boAt logo.
- Decisions and pitch lines must come from me. Ask, then write in my words. Do not write opinions for me.
Run: python3 scripts/slop_check.py before each commit that touches text.
