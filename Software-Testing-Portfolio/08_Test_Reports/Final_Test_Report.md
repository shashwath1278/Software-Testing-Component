# Final test execution report

**Application:** Customer Relationship Management (CRM) System  
**Period:** 25 November 2026  
**Team:** Shashwath Prabhu (1MS23IS113), Roshan Sharma (1MS23IS104), Saravanan S (1MS23IS112)  
**Processes:** Next.js `127.0.0.1:3001`, FastAPI `127.0.0.1:8001`

## 1. Result

| Suite | Passed | Failed | Notes |
|---|---|---|---|
| HTTP cases (equivalence, boundary, decision table, state, basis path, adversarial) | 36 | 0 | `testing/results/http-cases.txt` |
| Taiko UI | 5 | 0 | Five screenshots in `09_Evidence/screenshots/` |
| CrossHair contracts | 15 | 0 | All "Confirmed over all paths" |
| Vegeta, run alone | 2 profiles | 0 | `GET /` and `GET /api/customers`, 100% at 20/s |
| Schemathesis coverage | 4 operations | 10 operations | Spec gaps, plus 500s only while a second client was also running |

## 2. Black box

The twelve equivalence classes, eight boundaries, five decision-table columns, and six state transitions all matched the handlers. Search does not treat a SQL-shaped string as SQL. Deleting a customer removes that customer's deals.

## 3. White box

`clean_email` has V(G) = 4, `clean_name` has V(G) = 3, `deal_outcome` has V(G) = 5, and `list_deals` has V(G) = 3. The three `list_deals` paths were executed over HTTP. CrossHair confirmed the other paths, including every boolean combination of the deal decision. No statement-coverage percentage was measured.

## 4. API and load

Hand-written calls: 36 of 36 passed. Schemathesis generated 150 cases across 14 operations and failed 10 operations. Four of those failures are a correct 404 that the OpenAPI file omits. The 500s in the same run match `sqlite3.ProgrammingError` in the server log. An isolated repeat of the customer-list load was 200 of 200, mean 3.146 ms. The health load was 200 of 200, mean 12.157 ms.

## 5. Automation

Five Taiko scenarios passed in headless Chrome. The screenshots show the dashboard counts, the added customer, the empty search, the new note, and the deal stage control.

## 6. Defects

DEF-001 is the thread-bound SQLite connection, seen only when two clients overlapped. DEF-002 and DEF-003 are status codes the handlers return and the OpenAPI file does not list. All three are open.

## 7. What a demonstrator should be shown

1. http://127.0.0.1:3001 with six customers and the pipeline cards.
2. `testing/results/http-cases.txt` ending in `PASS 36` and `FAIL 0`.
3. A screenshot in `09_Evidence/screenshots/`.
4. The CrossHair log, fifteen confirmed lines.
5. The server traceback for DEF-001, then the clean Vegeta report at 100%.

## 8. Rerun

From `crm-system`, with both processes up:

```powershell
backend\.venv\Scripts\python.exe testing\run_http_cases.py
$env:TAIKO_BROWSER_PATH = "C:\Program Files\Google\Chrome\Application\chrome.exe"
node testing\ui\run.js
crosshair check --report_all --per_condition_timeout 15 testing\whitebox\contracts.py
schemathesis run http://127.0.0.1:8001/openapi.json --phases coverage --max-examples 2 --workers 1 --request-timeout 8
vegeta attack -duration=10s -rate=20 -targets=testing\performance\targets-customers.txt -output=testing\results\vegeta-customers.bin
vegeta report testing\results\vegeta-customers.bin
```
