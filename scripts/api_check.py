"""Calls the sandbox API, prints expected vs actual and saves each reply to docs/api-samples/.
Usage: python3 scripts/api_check.py            all read and ticket checks, then the booking probe
       python3 scripts/api_check.py --no-post  GET checks only (creates nothing)
"""
import json
import sys
from urllib.parse import urlencode

from common import ROOT, load_env, request

BASE = "https://api-production-ace1b4c4.up.railway.app/v1/d2c/"
OUT = ROOT / "docs" / "api-samples"
rows = []


def check(name, method, path, params, want_status, want=None, key=None):
    url, body = BASE + path, None
    if method == "GET":
        url += "?" + urlencode(params)
    else:
        body = params
    status, reply, ms = request(method, url, token=key, body=body)
    want = want or {}
    got = reply if isinstance(reply, dict) else {}
    ok = status == want_status and all(got.get(k) == v for k, v in want.items())
    expected = " ".join([str(want_status)] + ["%s=%s" % (k, json.dumps(v)) for k, v in want.items()])
    actual = " ".join([str(status)] + ["%s=%s" % (k, json.dumps(got.get(k))) for k in want])
    rows.append((name, expected, actual, "PASS" if ok else "FAIL", ms))
    sample = {"request": {"method": method, "path": "/v1/d2c/" + path, "params": params},
              "status": status, "ms": ms, "response": reply}
    (OUT / (name + ".json")).write_text(json.dumps(sample, indent=2, ensure_ascii=False) + "\n")
    print("| %-34s | %-48s | %-48s | %s | %5d ms |" % rows[-1])
    return status, got


def main():
    key = load_env().get("MESA_API_KEY")
    if not key:
        raise SystemExit("MESA_API_KEY is empty in .env")
    OUT.mkdir(parents=True, exist_ok=True)

    def get(name, path, params, status, want=None):
        return check(name, "GET", path, params, status, want, key)

    def post(name, path, params, status, want=None):
        return check(name, "POST", path, params, status, want, key)

    for phone, pin, status, want, label in [
        ("9200000301", "560102", 200, {"verified": True}, "verify_ok"),
        ("9200000301", "110001", 200, {"verified": False}, "verify_wrong_pin"),
        ("9200000404", "560102", 404, {"error": "CUSTOMER_NOT_FOUND"}, "verify_unknown"),
        ("9200000500", "560102", 500, {"error": "UPSTREAM_ERROR"}, "verify_server_error"),
        ("9200000450", "560001", 200, {"verified": True}, "verify_slow"),
    ]:
        get(label, "customers", {"phone": phone, "pincode": pin}, status, want)

    get("order_482301", "orders", {"order_id": "BOAT-482301"}, 200, {"status": "delivered"})
    get("order_482304", "orders", {"order_id": "BOAT-482304"}, 200, {"status": "in_transit"})
    get("order_482307", "orders", {"order_id": "BOAT-482307"}, 200, {"status": "cancelled"})
    get("order_999999", "orders", {"order_id": "BOAT-999999"}, 404, {"error": "ORDER_NOT_FOUND"})
    get("order_no_prefix", "orders", {"order_id": "482301"}, 200, {"order_id": "BOAT-482301"})

    for order, issue, status, want in [
        ("482301", "no_sound", 200, {"eligible": True}),
        ("482302", "not_charging", 200, {"eligible": False, "reason": "warranty_expired"}),
        ("482303", "water_damage", 200, {"eligible": False, "reason": "not_covered"}),
        ("482303", "physical_damage", 200, {"eligible": False, "reason": "not_covered"}),
        ("482304", "no_sound", 200, {"eligible": False, "reason": "not_delivered"}),
        ("482305", "no_sound", 409, {"error": "REPLACEMENT_EXISTS"}),
        ("482306", "bluetooth_pairing", 200, {"eligible": True}),
        ("482301", "screen_flicker", 422, {"error": "BAD_REQUEST", "field": "issue"}),
    ]:
        get("warranty_%s_%s" % (order, issue), "warranty",
            {"order_id": "BOAT-" + order, "issue": issue}, status, want)

    get("slots_560102", "pickup-slots", {"pincode": "560102"}, 200, {"serviceable": True})
    get("slots_799001", "pickup-slots", {"pincode": "799001"}, 200, {"serviceable": False, "slots": []})
    check("orders_without_key", "GET", "orders", {"order_id": "BOAT-482301"}, 401, {"error": "UNAUTHORIZED"})

    if "--no-post" in sys.argv:
        return

    base = {"phone": "9200000302", "reason": "other", "summary": "API check from setup. Not a real caller."}
    post("ticket_with_order_id", "tickets", dict(base, order_id="BOAT-482303"), 200, {"created": True})
    post("ticket_without_order_id", "tickets", base, 200, {"created": True})
    post("ticket_empty_order_id", "tickets", dict(base, order_id=""), 200, {"created": True})
    post("ticket_placeholder_order_id", "tickets", dict(base, order_id="%(order_id)s"), 200, {"order_id": None})
    post("ticket_null_text_order_id", "tickets", dict(base, order_id="null"), 200, {"order_id": None})
    post("ticket_bad_reason", "tickets", dict(base, reason="shipping_delay"), 422,
         {"error": "BAD_REQUEST", "field": "reason"})

    def book(name, order, issue, date, slot, status, want):
        return post(name, "replacements",
                    {"order_id": "BOAT-" + order, "issue": issue, "pickup_date": date, "slot": slot},
                    status, want)

    first = book("book_probe_482308_first", "482308", "no_sound", "2026-12-24", "morning", 200, {"created": True})
    second = book("book_probe_482308_second", "482308", "no_sound", "2026-12-24", "morning", 200, {"created": True})
    if "REPLACEMENT_EXISTS" in (first[1].get("error"), second[1].get("error")):
        print("\nSTOP: bookings are saved. Not booking 482301, 482302, 482305 or 482306.")
        return
    if first[0] != 200 or second[0] != 200:
        print("\nSTOP: the booking probe did not behave as expected. Read the two samples.")
        return
    book("book_482301_24_morning", "482301", "no_sound", "2026-12-24", "morning", 200, {"created": True})
    book("book_482301_26_morning", "482301", "no_sound", "2026-12-26", "morning", 409, {"error": "SLOT_NOT_AVAILABLE"})
    book("book_482302", "482302", "not_charging", "2026-12-24", "morning", 409, {"error": "NOT_ELIGIBLE"})
    book("book_482305", "482305", "no_sound", "2026-12-24", "morning", 409, {"error": "REPLACEMENT_EXISTS"})
    book("book_482306", "482306", "bluetooth_pairing", "2026-12-24", "morning", 409, {"error": "PICKUP_NOT_AVAILABLE"})


if __name__ == "__main__":
    main()
    failed = [r[0] for r in rows if r[3] == "FAIL"]
    print("\n%d checks, %d failed %s" % (len(rows), len(failed), failed))
