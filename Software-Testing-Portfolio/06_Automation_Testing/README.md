# Automation

UI automation is Taiko 1.4.3 in `testing/ui/run.js`. It uses the installed Chrome (`TAIKO_BROWSER_PATH`). Each scenario that passed saved a full-page screenshot.

| ID | What it did | Result | Screenshot |
|---|---|---|---|
| UI-01 | Open the dashboard. "Dashboard" and "Meera Iyer" are visible. Counts are 6 customers, 2 leads, 5 open deals | Pass | `09_Evidence/screenshots/ui-01-dashboard.png` |
| UI-02 | Add Portfolio Tester, Field Notes, portfolio@test.example. The new row is at the top of the table | Pass | `09_Evidence/screenshots/ui-02-customer-added.png` |
| UI-03 | Search `zzzz-no-such`. The page says no customers match | Pass | `09_Evidence/screenshots/ui-03-search-miss.png` |
| UI-04 | Open Meera Iyer, add the note "Asked about the winter fabric order.", and see that sentence | Pass | `09_Evidence/screenshots/ui-04-customer-note.png` |
| UI-05 | Open Deals. "Winter fabric order" is listed. Set its stage to won | Pass | `09_Evidence/screenshots/ui-05-deal-stage.png` |

After the screenshots, Portfolio Tester was deleted, the extra note on Meera Iyer was deleted, and "Winter fabric order" was set back to proposal.

## How to run

With the API on port 8001 and the site on port 3001:

```powershell
cd testing\ui
$env:TAIKO_SKIP_CHROMIUM_DOWNLOAD = "true"
npm install
$env:TAIKO_BROWSER_PATH = "C:\Program Files\Google\Chrome\Application\chrome.exe"
node run.js
```

The HTTP suite is `testing/run_http_cases.py`. CrossHair, Schemathesis, and Vegeta commands are in the final report.
