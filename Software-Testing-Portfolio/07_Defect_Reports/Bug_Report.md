# Defect report

**Application:** Customer Relationship Management (CRM) System  
**Date:** 25 November 2026  
**Team:** Shashwath Prabhu (1MS23IS113), Roshan Sharma (1MS23IS104), Saravanan S (1MS23IS112)

Three defects. None were fixed during the run.

## DEF-001 — Overlapping requests can use a SQLite connection on the wrong thread

| Field | Detail |
|---|---|
| ID | DEF-001 |
| Severity | Major |
| Priority | High |
| Status | Open |

**Steps.** Start the API. Run Schemathesis coverage against `/openapi.json` at the same time as Vegeta at 20 requests/second against `GET /api/customers`.

**Expected.** Each request gets the status the handler decides: 200, 201, 400, 404, or 422.

**Actual.** Some requests returned 500. The server log says `sqlite3.ProgrammingError: SQLite objects created in a thread can only be used in that same thread.` Vegeta recorded 9 such responses out of 200 on the customer list (95.5% success).

**Check that it is not the steady state.** The same Vegeta attack, with no second client, then returned 200 for all 200 requests, mean latency 3.146 ms. `GET /api/activities` alone returned 200. `DELETE /api/activities/0` alone returned 404. A customer body with `"status": {}` alone returned 422.

**Cause.** `connect()` in `backend/app/db.py` uses the sqlite3 default, which forbids moving a connection between threads. Under overlap, the connection created for a request is used on another thread in the server pool.

## DEF-002 — OpenAPI does not list 404

| Field | Detail |
|---|---|
| ID | DEF-002 |
| Severity | Major for the spec. The handler is doing the right thing |
| Priority | Medium |
| Status | Open |

**Steps.** `GET /api/customers/0`, `DELETE /api/customers/0`, `DELETE /api/deals/0`, `DELETE /api/activities/0`.

**Actual.** 404 with "Customer not found", "Deal not found", or "Activity not found".

**Spec.** Those operations document 200 or 204, and 422. They do not document 404. Schemathesis reports this as ST103.

## DEF-003 — OpenAPI does not list 400 for an unknown deal stage

| Field | Detail |
|---|---|
| ID | DEF-003 |
| Severity | Minor |
| Priority | Low |
| Status | Open |

**Steps.** `GET /api/deals?stage=archived`.

**Actual.** 400. Case BP-03 passed against the handler. The generated OpenAPI entry for the list does not advertise 400.

## Summary

| ID | Title | Severity | Status |
|---|---|---|---|
| DEF-001 | SQLite connection crosses threads when clients overlap | Major | Open |
| DEF-002 | 404 missing from the OpenAPI file | Major (spec) | Open |
| DEF-003 | 400 for an unknown stage filter missing from the OpenAPI file | Minor | Open |
