# API test results

## Hand-written cases

`testing/run_http_cases.py` against http://127.0.0.1:8001 on 25 November 2026.

36 cases, 36 passed, 0 failed. The groups are equivalence (EC-01 to EC-12), boundary (BV-01 to BV-08), decision table (DT-01 to DT-05), state transition (ST-01 to ST-06), basis path (BP-01 to BP-03), and adversarial (AD-01, AD-02).

AD-01 sent the search `'` OR 1=1 --. The API returned 0 customers. The quote was bound as text, not executed as SQL.

## Schemathesis

Schemathesis 4.34.2, coverage phase, 14 of 14 operations, 150 generated cases, 6.80 seconds.

| | Count |
|---|---|
| Operations passed | 4 |
| Operations failed | 10 |
| ST101 server error | 7 |
| ST103 undocumented status code | 10 |
| Seed | 36531860431890885486907140896758894823 |

Summary file: `testing/results/schemathesis-summary.txt`.

Two different findings are mixed in those 10 failures.

1. Missing status codes in the OpenAPI file. `DELETE /api/customers/0` returns 404 "Customer not found". The spec lists 204 and 422. The same gap exists for a missing deal and a missing activity, and for `GET /api/customers/0`. A later call of `DELETE /api/activities/0` with no other client running returned 404, which is the handler, and that 404 is still absent from the spec.
2. HTTP 500 while Schemathesis and Vegeta were both sending requests. The server log is `sqlite3.ProgrammingError`: a connection created on one thread was used on another. The same URLs, called afterwards one at a time, did not return 500. A bad `status` value of `{}` returned 422.

## Load

Vegeta 12.13.0, 20 requests/second, 10 seconds, 200 requests each.

| Target | When | Success | Latency |
|---|---|---|---|
| `GET /` | During the Schemathesis run. This route does not open SQLite | 100% were 200 | mean 12.157 ms, p95 56.987 ms, p99 140.044 ms, max 238.244 ms |
| `GET /api/customers` | Same time as Schemathesis | 95.5%. 191 were 200, 9 were 500 | mean 10.922 ms |
| `GET /api/customers` | Run again with no other client | 100% were 200 | mean 3.146 ms, p95 4.754 ms, p99 6.523 ms, max 7.117 ms |

Reports: `testing/results/vegeta-root.txt` and `testing/results/vegeta-customers.txt`. The customers file is the second, clean run. The 9 errors are recorded above from the first report, which that rerun replaced.
