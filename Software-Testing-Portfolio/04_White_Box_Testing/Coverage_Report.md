# Coverage report

**Tool:** CrossHair 0.0.114  
**Command:** `crosshair check --report_all --per_condition_timeout 15 testing/whitebox/contracts.py`  
**Exit code:** 0  
**Log:** `testing/results/crosshair.txt`

A line-coverage percentage was not collected. There is no coverage.py number for this run. What was measured is whether each contract held.

| | Count |
|---|---|
| Contracts | 15 |
| Confirmed | 15 |
| Not confirmed | 0 |
| `list_deals` basis paths executed over HTTP | 3 of 3 |

`amount_around_zero` is the only contract CrossHair searched as a range. The precondition was `-1 <= value <= 1`, and the postcondition `_ == (value >= 0)` was confirmed on that range.

The other contracts use one concrete input each, which is enough for those branches because the branch does not depend on a numeric domain beyond the length checks, and the length checks were sent at 120/121, 160/161, and 500/501.
