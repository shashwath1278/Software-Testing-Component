# Test plan

**Application:** Customer Relationship Management (CRM) System  
**Build:** local processes on 25 November 2026  
**Team:** Shashwath Prabhu (1MS23IS113), Roshan Sharma (1MS23IS104), Saravanan S (1MS23IS112)

## Objective

Check the customer, deal, and follow-up rules on the running API and in the browser, and record every case that does not match its oracle.

## Scope

| In scope | Out of scope |
|---|---|
| Create, read, update, delete for customers and deals | Login and roles. This build has no accounts |
| Follow-up create and the activity list | Email delivery. A follow-up is only a stored note |
| Dashboard numbers and the five screens | A hosted database |
| Fixed-rate load on `GET /` and `GET /api/customers` | A multi-hour soak |

## Techniques

| Technique | Oracle |
|---|---|
| Equivalence class | One sample stands for the class: valid customer, blank name, bad email, unknown status, hit and miss search |
| Boundary value | Amount 0 and -1, name 120 and 121, title 160 and 161, note 500 and 501 |
| Decision table | Customer exists, title present, amount non-negative, stage known. Validation runs before the lookup |
| State transition | new → qualified → proposal → won, and new → lost. Delete removes the deal |
| Basis path | `list_deals`: no filter, a known stage, an unknown stage |
| Adversarial | A search string that looks like SQL. Delete of an id that does not exist |
| White box | CrossHair on `backend/app/rules.py`, which the API calls |
| Generated API | Schemathesis coverage against `/openapi.json` |
| Load | Vegeta at 20 requests/second for 10 seconds |
| UI | Taiko in Chrome: dashboard, add, search miss, note, deal stage |

## Environment

| Piece | Value |
|---|---|
| OS | Windows, PowerShell |
| API | FastAPI, uvicorn, `127.0.0.1:8001` |
| Site | Next.js, `127.0.0.1:3001` |
| Browser | Installed Google Chrome via `TAIKO_BROWSER_PATH` |
| Database | `backend/data/crm.sqlite` |

## Exit

The run is complete for the cases in `08_Test_Reports/Final_Test_Report.md`. Created customers were deleted at the end of the HTTP suite. The UI customer "Portfolio Tester" was deleted after the screenshot was saved. The sample deal "Winter fabric order" was put back to `proposal` after the stage screenshot.
