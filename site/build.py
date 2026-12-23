"""Builds site/index.html (deck) and site/eval-set.html from tests/eval_set.md. Usage: python3 site/build.py"""
import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#cfc7c4;color:#2b2622;font-family:'Work Sans','Helvetica Neue',Arial,sans-serif}
.s{container-type:inline-size;width:min(96vw,1280px);aspect-ratio:16/9;margin:20px auto;background:#ebe5e3;overflow:hidden}
.in{height:100%;padding:3.6cqw 4.4cqw;display:flex;flex-direction:column;gap:1.6cqw;font-size:2.15cqw;line-height:1.35}
h1{font-size:6.2cqw;font-weight:300;line-height:1.02;letter-spacing:-.035em}
h2{font-size:3.9cqw;font-weight:300;line-height:1.06;letter-spacing:-.035em;max-width:88cqw}
b{font-weight:500;color:#0f7d45}
table{border-collapse:collapse;width:100%} td,th{border-bottom:1px solid #2b2622;padding:.38em .8em .38em 0;text-align:left;vertical-align:top}
th{font-weight:500}
pre{font:1.55cqw/1.45 Menlo,monospace;white-space:pre-wrap;background:#e1dad7;padding:1em}
.two{display:grid;grid-template-columns:1fr 1fr;gap:3cqw}
.flow{display:flex;align-items:stretch;gap:.6cqw;font-size:1.9cqw}
.flow div{background:#e1dad7;padding:.7em;flex:1} .flow span{align-self:center}
.flow div.h{background:#0f7d45;color:#fff}
.nine{display:grid;grid-template-columns:repeat(9,1fr);gap:.4cqw;font-size:1.7cqw;line-height:1.25}
.nine div{background:#e1dad7;padding:.6em} .nine div.h{background:#0f7d45;color:#fff}
.map{table-layout:fixed;font-size:1.65cqw} .map td{background:#e1dad7;border:.35cqw solid #ebe5e3;padding:.5em} .map th{border:0}
.foot{margin-top:auto;font-size:1.7cqw}
@media print{@page{size:13.333in 7.5in;margin:0}body{background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}.s{width:13.333in;margin:0;break-after:page}}
"""
def table(rows): return "<table>" + "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows) + "</table>"
def flow(*b): return '<div class="flow">' + "<span>&rarr;</span>".join("<div>%s</div>" % x for x in b) + "</div>"
def box(*b, human=()): return '<div class="flow">' + "<span>&rarr;</span>".join('<div class="%s">%s</div>' % ("h" if i in human else "", x) for i, x in enumerate(b)) + "</div>"
def nine(cells): return '<div class="nine">' + "".join('<div class="%s">%s</div>' % ("h" if h else "", t) for t, h in cells) + "</div>"
def head(rows): return "<table><tr>" + "".join("<th>%s</th>" % c for c in rows[0]) + "</tr>" + table(rows[1:])[7:]
S = [
 "<h1>boAt Warranty<br>Replacement Agent</h1><p style='font-size:2.8cqw'>A faulty product gets a pickup slot or a specialist ticket in one call.</p><p class='foot'>Aryan Wadhwa, Section B. Student prototype on mock data, not affiliated with boAt.</p>",
 "<h2>boAt sold 34 million units in a year.<br>A faulty one needs a pickup date or a ticket.</h2>" + table([["Who calls, and why","A buyer whose earbud, speaker, headphone, neckband or watch has a fault"],["Scale, FY2025","Over 34 million units sold in India; over 115 third-party service centres"],["Warranty calls a month (estimate)","28,000 / <b>57,000</b> / 113,000"],["Human cost per call (estimate)","\u20b917 / <b>\u20b935</b> / \u20b960"]]) + "<p class='foot'>Units and centres: boAt's updated draft prospectus, reported by BusinessToday, 29 October 2025. Calls = 34 million units \u00d7 1%, 2% or 4% a year \u00f7 12. Cost = \u20b925,000 \u00f7 1,500, \u20b935,000 \u00f7 1,000, \u20b945,000 \u00f7 750 calls. Low / base / high. No published rate was found.</p>",
 "<h2>Voice AI runs the checks every call repeats.<br>Where a check says no, a person takes over.</h2>" + nine([("Problem real<br><br>Yes",0),("Repeated<br><br>Yes",0),("Inputs exist<br><br>Yes. No photo or refund API",0),("Output valuable<br><br>Yes",0),("Impact measurable<br><br>Yes",0),("Failure risk OK<br><br>No for booking without a yes",1),("Judgement protected<br><br>Exceptions go to a person",1),("Return worth it<br><br>Only if calls stay short",0),("Owner clear<br><br>Yes",0)]) + table([["Agent","Verifies, asks the warranty system, offers real slots, books after a clear yes"],["Person","Damaged on arrival, wrong item, refund, angry caller, warranty exception"]]),
 "<h2>One test number takes you from fault to booked pickup</h2>" + table([["Call link","<a href='call.html'>wadhwaryan70-tty.github.io/boat-warranty-deck/call.html</a>"],["A real call to check","Bolna execution 206e9ce4, 3 min 46 s (recording needs account login)"],["Test mobile","9200000301"],["Test pincode","560102"],["Say","My Airdopes have no sound. Yes, I want the replacement. 24 December, morning. Yes, book it."]]),
 "<h2>Every booking passes verification, warranty,<br>a real slot and a yes</h2>" + box("Mobile and pincode","Verify","Warranty check","Pickup slots","Read back","Clear yes","Book", human=(5,)) + head([["If","The agent"],["Wrong pincode","Asks once more, says nothing about the account, then offers a specialist"],["Not covered or expired","Gives the reason, books nothing, offers a ticket"],["Replacement already open","Reads its number and pickup time, books nothing new"],["\u201cLet me think\u201d","Books nothing"]]),
 "<h2>Seven tools run the call.<br>The API, not the AI, decides eligibility.</h2><table class='map'><tr><th>Trigger</th><th>Input</th><th>Processing</th><th>AI</th><th>Output</th></tr><tr><td>Caller with a faulty product</td><td>Deepgram nova-3 hears</td><td>Bolna runs the call</td><td>gpt-4.1-mini picks the tool</td><td>ElevenLabs speaks</td></tr><tr><td>Caller says yes</td><td>Six API tools</td><td>API decides eligibility and slots</td><td>Never decides eligibility</td><td>Replacement or ticket number</td></tr><tr><td>Exception</td><td>Reason and summary</td><td>raise_ticket, then transfer_call</td><td></td><td>Human specialist</td></tr></table>" + box("Caller stops","Final text","LLM picks tool","Tool, about 0.55 s","LLM writes reply","First audio") + "<p>After a tool: median 4.5 s from final text to answer.</p>",
 "<h2>12 of 13 case tests pass.<br>The transfer to a person is still untested.</h2><div class='two'><div>" + table([["Case tests","12 of 13"],["All tests","30 of 35 (86%)"],["90% gate","<b>not met</b>"],["First words, median / worst","0.64 s / 3.3 s"],["After a tool, median / worst","4.5 s / 9.9 s"],["3 calls, avg 145 s","15 US cents each"]]) + "</div><div><p><b>Failure we found and fixed:</b> asked to change the day after booking, Tara booked a second replacement (R P L 6400, then 4856). One booking per order is now a rule.</p><pre>Caller: yes go ahead book it\nbook_replacement BOAT-482301, no_sound,\n  2026-12-24, morning  \u2192 RPL-6400\nTara: Your replacement number is\n  R P L 6 4 0 0.</pre></div></div><p class='foot'>Most tests ran as chat. Delays and cost: 3 real calls, 28 turns.</p>",
 "<h2>It saves money only if calls average<br>under 3.7 minutes</h2>" + head([["Per 10,000 calls a month (estimates)","Bad","Base","Good"],["Human cost per call","\u20b917","\u20b935","\u20b960"],["AI minutes and cost per call","4 min, \u20b923","2.5 min, \u20b914","1.5 min, \u20b99"],["Monthly saving","<b>loses \u20b91.3 lakh</b>","<b>\u20b968,000</b>","<b>\u20b92.7 lakh</b>"],["Setup cost","\u20b95 lakh","\u20b93 lakh","\u20b92 lakh"],["Payback","never","5 months","1 month"]]) + "<p class='foot'>Saving = 10,000 \u00d7 60% completed by AI \u00d7 human cost, minus AI cost of all 10,000 calls. AI cost = minutes \u00d7 6.2 US cents (3 real calls: 45 cents, 436 s) \u00d7 \u20b992. Our calls averaged 2.4 minutes. Break-even = 60% \u00d7 \u20b935 \u00f7 \u20b95.7.</p>",
 "<h2>Three risks, and where the second lock<br>is still missing</h2>" + head([["Risk","Lock 1: agent rule","Lock 2: system"],["Data shared with the wrong person","Nothing before verified","<b>Missing:</b> order lookup needs only an order ID"],["Booking without consent","Only after a clear yes","<b>Missing:</b> the API cannot know what was said"],["Invented answer or silent failure","Only tool results; one retry","API refuses ineligible orders and unlisted slots"]]) + "<p>Testing found a double booking; fixed and held on a real call. Known limit: the sandbox does not save bookings. Production fix: a token issued at verification, booking in two steps (hold, then confirm), and a refusal of repeat bookings.</p>",
 "<h2>Ask: a four-week pilot, starting at<br>5% of warranty calls</h2>" + head([["Proposed targets",""],["Week 1","Internal test"],["Weeks 2, 3, 4","5%, 15%, 25% of calls"],["Main measure","Eligible replacement calls completed without a human"],["Go if","At least 60%, no booking without a yes, no data before verification, cost per completed call below a human call"],["Stop at once","Any privacy leak"]]),
]
def page(title, body, css=CSS):
    return "<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><meta name='robots' content='noindex'><link href='https://fonts.googleapis.com/css2?family=Work+Sans:wght@300;400;500&display=swap' rel='stylesheet'><title>%s</title><style>%s</style><body>%s</body></html>" % (title, css, body)
out = ROOT / "site"
(out / "index.html").write_text(page("boAt warranty agent: pitch", "".join("<section class='s'><div class='in'>%s</div></section>" % s for s in S)))
md = (ROOT / "tests" / "eval_set.md").read_text().splitlines()
rows = [[html.escape(c.strip()) for c in l.strip().strip("|").split("|")][:9] for l in md if l.startswith("|") and not l.startswith("|---")]
intro = "".join("<p>%s</p>" % html.escape(l) for l in md if l.startswith(("Severity", "Release")))
ecss = "body{font:14px/1.4 'Helvetica Neue',Arial,sans-serif;color:#111;background:#fbfbf8;padding:24px}p{margin:8px 0}div{overflow-x:auto}table{border-collapse:collapse;min-width:1100px}td,th{border:1px solid #999;padding:6px;text-align:left;vertical-align:top}"
tbl = "<div><table><tr>%s</tr>%s</table></div>" % ("".join("<th>%s</th>" % c for c in rows[0]), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows[1:]))
(out / "eval-set.html").write_text(page("boAt warranty agent: eval set", "<h1>Eval set: boAt warranty voice agent</h1>" + intro + tbl, ecss))
print(len(S), "slides,", len(rows) - 1, "tests")

# call page; the pk_ key is Bolna's public widget key, locked to the Pages domain and rate limited
KEY = (out / "widget_key.txt").read_text().strip()
AGENT = "30683208-d9d4-43f5-a71c-13f5b9c1bd62"
ccss = "body{font:18px/1.5 'Work Sans','Helvetica Neue',Arial,sans-serif;background:#ebe5e3;color:#2b2622;max-width:620px;margin:0 auto;padding:32px 20px}h1{font-weight:300;font-size:clamp(28px,6.5vw,36px);line-height:1.05;letter-spacing:-.03em;margin:0 0 16px}p,ol{margin:14px 0}ol{padding-left:1.3em}.call{margin:24px 0;min-height:80px}small{font-size:14px}"
body = """<h1>Talk to Tara about a faulty boAt product</h1>
<p>Tara is an AI voice agent. She checks your warranty and books a free replacement pickup, or raises a ticket for a person. Student prototype on mock data, not affiliated with boAt.</p>
<div class='call'><bolna-widget agent-id="%s" public-key="%s" variant="card" heading="Call Tara" subheading="Tap, then allow the microphone"></bolna-widget></div>
<p>Press the call button, then allow the microphone. Use a headset if you can. A call can last up to 5 minutes.</p>
<p><b>Try this</b> (say numbers one digit at a time):</p>
<ol><li>9200000301</li><li>560102</li><li>My Airdopes have no sound</li><li>Yes, I want the replacement</li><li>24 December, morning</li><li>Yes, book it</li></ol>
<p><small>If nothing happens: check the microphone is allowed for this site, then reload. In the browser call, Tara cannot transfer you to a phone; she raises a ticket instead.</small></p>
<script src="https://cdn.jsdelivr.net/gh/bolna-ai/web-call@v3.2.0/dist/bolna-widget.min.js" async></script>""" % (AGENT, KEY)
body += "<script>customElements.whenDefined('bolna-widget').then(function f(){var r=document.querySelector('bolna-widget').shadowRoot;if(!r||!r.querySelector('.mic'))return setTimeout(f,100);var s=document.createElement('style');s.textContent='.mic::before{background:#0f7d45!important}';r.appendChild(s)})</script>"
(out / "call.html").write_text(page("Talk to Tara: boAt warranty prototype", body, ccss))
