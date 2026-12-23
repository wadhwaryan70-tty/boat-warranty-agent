"""Builds site/index.html (deck) and site/eval-set.html from tests/eval_set.md. Usage: python3 site/build.py"""
import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#d9d9d4;color:#111;font-family:'Helvetica Neue',Arial,sans-serif}
.s{container-type:inline-size;width:min(96vw,1280px);aspect-ratio:16/9;margin:20px auto;background:#fbfbf8;overflow:hidden}
.in{height:100%;padding:5cqw;display:flex;flex-direction:column;gap:2.2cqw;font-size:1.85cqw;line-height:1.4}
h1{font-size:4.6cqw;line-height:1.08;letter-spacing:-.01em}
h2{font-size:3.3cqw;line-height:1.12;letter-spacing:-.01em;max-width:86cqw}
b,.a{color:#b3261e}
ul{padding-left:1.3em} li{margin-bottom:.35em}
table{border-collapse:collapse;width:100%} td,th{border-bottom:1px solid #999;padding:.45em .8em .45em 0;text-align:left;vertical-align:top}
pre{font:1.4cqw/1.5 Menlo,monospace;white-space:pre-wrap;border-left:3px solid #b3261e;padding-left:1em}
.two{display:grid;grid-template-columns:1fr 1fr;gap:3cqw}
.flow{display:flex;align-items:stretch;gap:.8cqw;font-size:1.6cqw}
.flow div{border:2px solid #111;padding:.7em;flex:1} .flow span{align-self:center}
.foot{margin-top:auto;font-size:1.35cqw}
@media print{@page{size:13.333in 7.5in;margin:0}body{background:#fff}.s{width:13.333in;margin:0;break-after:page}}
"""
def ul(*i): return "<ul>" + "".join("<li>%s</li>" % x for x in i) + "</ul>"
def table(rows): return "<table>" + "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows) + "</table>"
def flow(*b): return '<div class="flow">' + "<span>&rarr;</span>".join("<div>%s</div>" % x for x in b) + "</div>"
S = [
 "<h1>boAt Warranty<br>Replacement Agent</h1><p style='font-size:2.6cqw'>A faulty product gets a pickup slot or a specialist ticket in one call.</p><p class='foot'>Aryan Wadhwa, Section B. Student prototype on mock data, not affiliated with boAt.</p>",
 "<h2>A caller with a dead earbud needs a pickup date, not a queue</h2>" + table([["Who calls","A buyer whose earbuds, speaker, headphones, neckband or watch has a fault"],["Why","No sound, not charging, not pairing, battery, damage, water, or where is my order"],["What they need","A replacement number and pickup slot, or a ticket number and callback time"],["How many such calls","not yet measured"],["What one costs boAt today","not yet measured"]]),
 "<h2>Voice AI does the rule checks; people take the judgement calls</h2><div class='two'><div><p><b>Agent does</b></p>" + ul("Checks mobile number and delivery pincode","Asks the warranty system, never decides itself","Offers only pickup slots the system returns","Books only after a clear yes") + "</div><div><p><b>A person takes over</b></p>" + ul("Product arrived damaged, or wrong item","Refund request","Angry caller, or asks for a person","Not covered, no pickup, or system down") + "</div></div>",
 "<h2>Try it: one test number takes you from fault to booked pickup</h2>" + table([["Call link","not yet set up"],["60-second recording","not yet recorded"],["Test mobile","9200000301"],["Test pincode","560102"],["Say","My Airdopes have no sound. Yes, I want the replacement. 24 December, morning. Yes, book it."]]),
 "<h2>Every booking passes verification, warranty, a real slot and a yes</h2>" + flow("Mobile + pincode","Verify","Warranty check","Pickup slots","Read back","Clear yes","Book") + table([["Wrong pincode","Asks once more, says nothing about the account, then offers a specialist"],["Not covered or expired","Gives the reason, books nothing, offers a ticket"],["Replacement already open","Reads its number and pickup time, books nothing new"],["\u201cLet me think\u201d","Books nothing"]]),
 "<h2>Seven tools behind one phone call</h2>" + flow("Caller<br>phone, Bolna + Plivo","Speech to text<br>Deepgram nova-3","LLM<br>gpt-4.1-mini","Voice<br>ElevenLabs flash v2.5") + table([["Six API tools","verify_customer, get_order_status, check_warranty, get_pickup_slots, book_replacement, raise_ticket"],["Handoff","transfer_call, only after a ticket exists. Not yet tested on a phone"],["Backups","Azure gpt-4.1-mini, Sarvam saaras:v3, Sarvam bulbul:v3. Configured, never triggered in a test"],["Delay, one call","Tools about 0.55 s. First words: median 0.84 s. Answer after a tool: median 5.2 s"]]),
 "<h2>12 of 13 case tests pass; human handoff still fails</h2><div class='two'><div>" + table([["Case tests passing, latest run","12 of 13 (T11 not passed)"],["Extra tests run","5 of 14, all pass"],["Release gate","<b>not met</b>"],["First words, median / worst","0.84 s / 1.23 s"],["After a tool, median / worst","5.2 s / 7.9 s"],["One 92 s phone call","12 US cents"]]) + "</div><div><p><b>Found and fixed:</b> \u201cMy speaker battery is swollen and hot\u201d got a product question and no warning. The safety rule now sits first in the prompt.</p><pre>Caller: yes go ahead book it\nbook_replacement BOAT-482301, no_sound,\n  2026-12-24, morning  \u2192 RPL-6400\nTara: Your replacement number is\n  R P L 6 4 0 0.</pre></div></div><p class='foot'>Text chat tests ran while the prompt was being fixed; not every test was rerun on the final version. Delays are from one phone call, measured from the final transcript.</p>",
 "<h2>A call costs cents; the saving needs boAt's own cost per call</h2>" + table([["AI cost, one completed 92-second call","12 US cents (Bolna's charge)"],["Human cost per call","not yet measured"],["Monthly calls, and share the agent completes","not yet measured"],["Monthly saving","calls \u00d7 share completed by AI \u00d7 human cost per call, minus AI cost of all calls"],["Payback in months","setup cost \u00f7 monthly saving"]]),
 "<h2>Three risks, and where the second lock is still missing</h2>" + table([["Risk","Lock 1: agent rule","Lock 2: system"],["Data shared with the wrong person","Nothing before verified","None yet: order lookup answers with only an order ID"],["Booking without consent","Only after a clear yes","None yet: the API cannot know what was said"],["Invented answer or silent failure","Only tool results; one retry","API refuses ineligible orders and unlisted slots"]]) + "<p><b>Known limit:</b> the sandbox does not save bookings, so only the prompt stops a second one. Production fix: the API issues a token at verification that every later call must carry, and rejects a repeat booking.</p>",
 "<h2>Ask: a four-week pilot, starting at 5% of warranty calls</h2>" + table([["Week 1","Internal test"],["Week 2 / 3 / 4","5% / 15% / 25% of calls"],["Main measure","Eligible replacement calls completed without a human"],["Go if (proposed targets)","At least 60%, no booking without a yes, no data before verification, cost per completed call below a human call"],["Stop at once","Any privacy leak"]]),
]
def page(title, body, css=CSS):
    return "<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><meta name='robots' content='noindex'><title>%s</title><style>%s</style><body>%s</body></html>" % (title, css, body)
out = ROOT / "site"
(out / "index.html").write_text(page("boAt warranty agent: pitch", "".join("<section class='s'><div class='in'>%s</div></section>" % s for s in S)))
md = (ROOT / "tests" / "eval_set.md").read_text().splitlines()
rows = [[html.escape(c.strip()) for c in l.strip().strip("|").split("|")][:9] for l in md if l.startswith("|") and not l.startswith("|---")]
intro = "".join("<p>%s</p>" % html.escape(l) for l in md if l.startswith(("Severity", "Release")))
ecss = "body{font:14px/1.4 'Helvetica Neue',Arial,sans-serif;color:#111;background:#fbfbf8;padding:24px}p{margin:8px 0}div{overflow-x:auto}table{border-collapse:collapse;min-width:1100px}td,th{border:1px solid #999;padding:6px;text-align:left;vertical-align:top}"
tbl = "<div><table><tr>%s</tr>%s</table></div>" % ("".join("<th>%s</th>" % c for c in rows[0]), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows[1:]))
(out / "eval-set.html").write_text(page("boAt warranty agent: eval set", "<h1>Eval set: boAt warranty voice agent</h1>" + intro + tbl, ecss))
print(len(S), "slides,", len(rows) - 1, "tests")
