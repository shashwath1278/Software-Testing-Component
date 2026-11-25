# Boundary value analysis

The edges that were executed. The rule is in `backend/app/rules.py`.

| ID | Boundary | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| BV-01 | Amount 0, the lowest allowed | deal amount `0` | 201 | 201 | Pass |
| BV-02 | Amount -1, just below 0 | deal amount `-1` | 422 | 422 | Pass |
| BV-03 | Name length 120 | 120 letters `N` | 201 | 201 | Pass |
| BV-04 | Name length 121 | 121 letters `N` | 422 | 422 | Pass |
| BV-05 | Title length 160 | 160 letters `T` | 201 | 201 | Pass |
| BV-06 | Title length 161 | 161 letters `T` | 422 | 422 | Pass |
| BV-07 | Note length 500 | 500 letters `x` | 201 | 201 | Pass |
| BV-08 | Note length 501 | 501 letters `x` | 422 | 422 | Pass |

CrossHair also checked amount `-1`, `0`, and `1` inside `amount_allowed`. That contract was confirmed. It is the same boundary as BV-01 and BV-02, proved on the function the API calls.
