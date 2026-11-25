# State transition testing

A deal stage is the state. The API accepts any of the five names from any of the five names. The executed path is the pipeline a salesperson would walk, plus a direct loss, plus a name that is not a stage.

```text
new --> qualified --> proposal --> won
new --> lost
any stage -- unknown name --> rejected, stage unchanged
customer deleted --> deal is gone
```

| ID | Start | Action | Expected end | Actual | Result |
|---|---|---|---|---|---|
| ST-01 | new | set stage qualified | qualified, 200 | qualified | Pass |
| ST-02 | qualified | set stage proposal | proposal, 200 | proposal | Pass |
| ST-03 | proposal | set stage won | won, 200 | won | Pass |
| ST-04 | new | set stage lost | lost, 200 | lost | Pass |
| ST-05 | won | set stage `archived` | 422 | 422 | Pass |
| ST-06 | customer exists, with deals | DELETE the customer | 404 on the customer, those deal ids are gone | 404, deals gone | Pass |

The UI scenario UI-05 moved "Winter fabric order" to won on screen and saved a screenshot. That deal was set back to `proposal` after the shot, which is the seed stage.
