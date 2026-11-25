# Screenshots

Taken by Taiko on 25 November 2026, headless Chrome, 1280 by 900.

| File | Scenario |
|---|---|
| `ui-01-dashboard.png` | Dashboard. 6 customers, 2 leads, 5 open deals, pipeline ₹4,46,000 |
| `ui-02-customer-added.png` | Portfolio Tester added at the top of the customer table |
| `ui-03-search-miss.png` | Search `zzzz-no-such` shows no match |
| `ui-04-customer-note.png` | Note added on Meera Iyer |
| `ui-05-deal-stage.png` | Deals page with Winter fabric order |

Text logs that back the same run:

| File | What it shows |
|---|---|
| `testing/results/http-cases.txt` | 36 HTTP cases, all pass |
| `testing/results/crosshair.txt` | 15 confirmed contracts |
| `testing/results/schemathesis-summary.txt` | 4 operations passed, 10 failed |
| `testing/results/vegeta-root.txt` | Health load, 100% |
| `testing/results/vegeta-customers.txt` | Customer list load run alone, 100% |
