"""Black-box cases against the running CRM API.

Writes one line per case: ID, technique, expected, actual, pass or fail.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request
from pathlib import Path

BASE = "http://127.0.0.1:8001"
OUT = Path(__file__).resolve().parents[1] / "testing" / "results" / "http-cases.txt"
created: list[int] = []


def call(method: str, path: str, body: dict | None = None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(BASE + path, data=data, method=method)
    if body is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req) as res:
            raw = res.read()
            return res.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            payload = raw.decode()[:180]
        return exc.code, payload


def check(case_id: str, technique: str, ok: bool, detail: str, rows: list[str]) -> None:
    rows.append(f"{case_id}\t{technique}\t{'PASS' if ok else 'FAIL'}\t{detail}")
    print(rows[-1])


def customer(name: str, **extra) -> dict:
    body = {"name": name, "email": "", "phone": "", "company": "", "status": "lead"}
    body.update(extra)
    return body


def main() -> None:
    rows: list[str] = []
    code, people = call("GET", "/api/customers")
    check("EC-01", "equivalence", code == 200 and any(p["name"] == "Meera Iyer" for p in people), f"GET customers {code}, count {len(people)}", rows)

    code, found = call("GET", "/api/customers?q=Meera")
    check("EC-02", "equivalence", code == 200 and len(found) == 1 and found[0]["name"] == "Meera Iyer", f"search hit {code} {[p['name'] for p in found]}", rows)

    code, missed = call("GET", "/api/customers?q=zzzz-no-such")
    check("EC-03", "equivalence", code == 200 and missed == [], f"search miss {code} {missed}", rows)

    code, made = call("POST", "/api/customers", customer("Nila Rao", email="nila@field.example", company="Field Books", status="active"))
    if code == 201:
        created.append(made["id"])
    check("EC-04", "equivalence", code == 201 and made["status"] == "active", f"valid customer {code}", rows)

    code, _ = call("POST", "/api/customers", customer("   "))
    check("EC-05", "equivalence", code == 422, f"blank name {code}", rows)

    code, _ = call("POST", "/api/customers", customer("Bad Email", email="nope"))
    check("EC-06", "equivalence", code == 422, f"email without @ {code}", rows)

    code, _ = call("POST", "/api/customers", customer("Vip Person", status="vip"))
    check("EC-07", "equivalence", code == 422, f"unknown status {code}", rows)

    code, _ = call("GET", "/api/customers/99999")
    check("EC-08", "equivalence", code == 404, f"missing customer {code}", rows)

    owner = created[0]
    code, deal = call("POST", "/api/deals", {"customer_id": owner, "title": "Spring catalog", "amount": 25000, "stage": "new"})
    deal_id = deal["id"] if code == 201 else None
    check("EC-09", "equivalence", code == 201 and deal["stage"] == "new", f"valid deal {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": 99999, "title": "Ghost", "amount": 10, "stage": "new"})
    check("EC-10", "equivalence", code == 404, f"deal for missing customer {code}", rows)

    code, note = call("POST", "/api/activities", {"customer_id": owner, "kind": "call", "body": "Confirmed the print run."})
    check("EC-11", "equivalence", code == 201 and note["kind"] == "call", f"valid call {code}", rows)

    code, _ = call("POST", "/api/activities", {"customer_id": owner, "kind": "fax", "body": "no"})
    check("EC-12", "equivalence", code == 422, f"unknown activity kind {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": owner, "title": "Zero", "amount": 0, "stage": "new"})
    zero_id = _["id"] if code == 201 else None
    check("BV-01", "boundary", code == 201, f"amount 0 {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": owner, "title": "Negative", "amount": -1, "stage": "new"})
    check("BV-02", "boundary", code == 422, f"amount -1 {code}", rows)

    code, _ = call("POST", "/api/customers", customer("N" * 120, email="edge@name.example"))
    if code == 201:
        created.append(_["id"])
    check("BV-03", "boundary", code == 201, f"name length 120 {code}", rows)

    code, _ = call("POST", "/api/customers", customer("N" * 121))
    check("BV-04", "boundary", code == 422, f"name length 121 {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": owner, "title": "T" * 160, "amount": 1, "stage": "new"})
    title_id = _["id"] if code == 201 else None
    check("BV-05", "boundary", code == 201, f"title length 160 {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": owner, "title": "T" * 161, "amount": 1, "stage": "new"})
    check("BV-06", "boundary", code == 422, f"title length 161 {code}", rows)

    code, _ = call("POST", "/api/activities", {"customer_id": owner, "kind": "note", "body": "x" * 500})
    check("BV-07", "boundary", code == 201, f"note length 500 {code}", rows)

    code, _ = call("POST", "/api/activities", {"customer_id": owner, "kind": "note", "body": "x" * 501})
    check("BV-08", "boundary", code == 422, f"note length 501 {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": owner, "title": "All good", "amount": 5, "stage": "qualified"})
    check("DT-01", "decision-table", code == 201, f"exists, title, amount, stage {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": 99999, "title": "Missing person", "amount": 5, "stage": "new"})
    check("DT-02", "decision-table", code == 404, f"customer missing {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": owner, "title": "   ", "amount": 5, "stage": "new"})
    check("DT-03", "decision-table", code == 422, f"blank title {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": owner, "title": "Bad amount", "amount": -1, "stage": "new"})
    check("DT-04", "decision-table", code == 422, f"negative amount {code}", rows)

    code, _ = call("POST", "/api/deals", {"customer_id": owner, "title": "Bad stage", "amount": 5, "stage": "archived"})
    check("DT-05", "decision-table", code == 422, f"unknown stage {code}", rows)

    code, moved = call("PUT", f"/api/deals/{deal_id}", {"customer_id": owner, "title": "Spring catalog", "amount": 25000, "stage": "qualified"})
    check("ST-01", "state-transition", code == 200 and moved["stage"] == "qualified", f"new to qualified {code}", rows)

    code, moved = call("PUT", f"/api/deals/{deal_id}", {"customer_id": owner, "title": "Spring catalog", "amount": 25000, "stage": "proposal"})
    check("ST-02", "state-transition", code == 200 and moved["stage"] == "proposal", f"qualified to proposal {code}", rows)

    code, moved = call("PUT", f"/api/deals/{deal_id}", {"customer_id": owner, "title": "Spring catalog", "amount": 25000, "stage": "won"})
    check("ST-03", "state-transition", code == 200 and moved["stage"] == "won", f"proposal to won {code}", rows)

    code, lost = call("POST", "/api/deals", {"customer_id": owner, "title": "Direct loss", "amount": 3, "stage": "new"})
    lost_id = lost["id"] if code == 201 else None
    code, lost = call("PUT", f"/api/deals/{lost_id}", {"customer_id": owner, "title": "Direct loss", "amount": 3, "stage": "lost"})
    check("ST-04", "state-transition", code == 200 and lost["stage"] == "lost", f"new to lost {code}", rows)

    code, _ = call("PUT", f"/api/deals/{deal_id}", {"customer_id": owner, "title": "Spring catalog", "amount": 25000, "stage": "archived"})
    check("ST-05", "state-transition", code == 422, f"unknown stage on update {code}", rows)

    code, listed = call("GET", "/api/deals")
    check("BP-01", "basis-path", code == 200 and isinstance(listed, list), f"list all deals {code}", rows)

    code, won = call("GET", "/api/deals?stage=won")
    check("BP-02", "basis-path", code == 200 and all(item["stage"] == "won" for item in won) and any(item["id"] == deal_id for item in won), f"filter won {code} count {len(won)}", rows)

    code, _ = call("GET", "/api/deals?stage=archived")
    check("BP-03", "basis-path", code == 400, f"unknown stage filter {code}", rows)

    code, injected = call("GET", "/api/customers?q=" + urllib.parse.quote("' OR 1=1 --"))
    check("AD-01", "adversarial", code == 200 and len(injected) < 6, f"search is not SQL, returned {len(injected)}", rows)

    code, _ = call("DELETE", "/api/customers/99999")
    check("AD-02", "adversarial", code == 404, f"delete missing customer {code}", rows)

    for cid in created:
        call("DELETE", f"/api/customers/{cid}")
    code, _ = call("GET", f"/api/customers/{owner}")
    code_deal, leftover = call("GET", "/api/deals")
    still = any(item["id"] in {deal_id, zero_id, title_id, lost_id} for item in leftover) if code_deal == 200 else True
    check("ST-06", "state-transition", code == 404 and not still, f"customer gone {code}, deals remain {still}", rows)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    passed = sum(1 for row in rows if "\tPASS\t" in row)
    failed = len(rows) - passed
    summary = f"TOTAL\t{len(rows)}\tPASS {passed}\tFAIL {failed}"
    rows.append(summary)
    OUT.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(summary)


if __name__ == "__main__":
    import urllib.parse

    main()
