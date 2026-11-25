# Decision table testing

Creating a deal has four conditions. The body is checked first. The customer lookup runs only when the title, amount, and stage are acceptable. That order is `deal_outcome` in `backend/app/rules.py`, and it is what the API does.

| Rule | Customer exists | Title present | Amount ≥ 0 | Stage known | Expected |
|---|---|---|---|---|---|
| DT-01 | Yes | Yes | Yes | Yes | 201 |
| DT-02 | No | Yes | Yes | Yes | 404 |
| DT-03 | Yes | No | Yes | Yes | 422 |
| DT-04 | Yes | Yes | No | Yes | 422 |
| DT-05 | Yes | Yes | Yes | No | 422 |

| ID | Sent | Actual | Result |
|---|---|---|---|
| DT-01 | Existing customer, title "All good", amount 5, stage qualified | 201 | Pass |
| DT-02 | Customer 99999, valid title, amount, and stage | 404 | Pass |
| DT-03 | Title `"   "` | 422 | Pass |
| DT-04 | Amount -1 | 422 | Pass |
| DT-05 | Stage `archived` | 422 | Pass |

CrossHair confirmed `deal_outcome` for every combination of the four booleans. The five rows above are the HTTP columns. The other boolean mixes (for example a missing customer and a blank title) are specified to return 422, because validation fails before the lookup. Those mixes were covered by the CrossHair postcondition, not by a separate HTTP call.
