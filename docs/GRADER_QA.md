# Grader questions

Answers are Aryan's, fact-checked and cut to under 30 seconds. "Waiting" means not yet answered. Facts below each question are for checking, not answers.

## Why this stack? What would you change at 10,000 calls a day?
Waiting. Facts: gpt-4.1-mini takes temperature 0.2 and retires 31 December on Bolna. Nothing has been load tested.

## Where does the time go?
Waiting. Facts: endpointing 500 ms; model 0.5 to 2.4 s; tool about 0.55 s; answer after a tool median 4.5 s, worst 9.9 s. The filler line playing before the call is our reading, not confirmed.

## What happens if the LLM, STT, TTS or API goes down?
Waiting. Facts: backups Azure gpt-4.1-mini, Sarvam saaras:v3 and bulbul:v3, never triggered. API 500: one retry, then a ticket (chat T13). If tickets fail too, the agent says it cannot confirm.

## How do you stop it inventing an answer?
Waiting. Facts: only tool results and prompt facts; it once said "brand new" with no source, then fixed.

## How do you know it is good? What did you try that failed?
Waiting. Facts: 30 of 35; double booking, missing safety warning, a prompt line that made it say "water_damage" aloud.

## Who is the buyer? What does a call cost? What do they save?
Waiting. Facts: head of customer support; about 15 US cents a call over 3 calls; base estimate ₹68,000 a month per 10,000 calls.

## What stops a stranger getting order details? Which rules are held only by the prompt?
Waiting. Facts: mobile plus pincode, held by the prompt; "clear yes" also prompt only.

## Which check nearly killed this? What did you cut and why?
Waiting. Facts: return (check 08) is conditional on short calls; cut refunds, photo proof, messages, other languages.
