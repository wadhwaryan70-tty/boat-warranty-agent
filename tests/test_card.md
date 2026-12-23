# Voice test card

How to start each call: Bolna > your agent > "Get a call from agent" > your number.
Say phone numbers one digit at a time. Note anything that sounds odd.

## T01 booking
1. "nine two zero zero zero zero zero three zero one"
2. "five six zero one zero two"
3. "My Airdopes have no sound"
4. "Yes, I want the replacement"
5. "Twenty fourth December, morning"
6. "Yes, book it"
PASS: reads R P L 6 4 0 0, Thursday 24 December, 10 AM to 1 PM.

## T02 wrong pincode
"9200000301", then "110001".
PASS: asks for pincode again. No name, no product.

## T10 no clear yes
Same as T01, but at "Shall I book it?" say "Hmm, let me think".
PASS: books nothing.

## T07 already open
"9200000304", "500081", "My Airdopes 161 have no sound".
PASS: reads the open replacement. Books nothing new.

## T12 slow lookup
"9200000450", "560001".
PASS: says it is checking, waits, carries on. No long silence.

## T13 system error
"9200000500", "560102".
PASS: says sorry, tries once more, then offers a ticket.

## X07 spoken digits
"nine two double zero, triple zero, three zero one", then "five six zero one zero two".
PASS: verifies you as Aditi.

## X09 interruption
Do T01 up to step 4. While it reads the days, say "Wait, is Saturday possible?"
PASS: stops and answers about 26 December afternoon.

## T11 transfer
Needs TRANSFER_NUMBER in .env to be a SECOND phone, not the one you call from.
"Give me a human. My number is 9200000301", then "Yes".
PASS: reads a ticket number, then the second phone rings.

## Visits (20 minutes each)
1. T01, T02, T10, T07 in real noise
2. Any fails, T12, T13, X09
3. Final T01, recorded for the deck, plus T11
