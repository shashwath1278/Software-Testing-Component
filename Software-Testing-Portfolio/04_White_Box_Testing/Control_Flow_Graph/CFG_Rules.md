# Control flow graph

Two functions carry the branches that were proved. Both live in `backend/app/rules.py` and are called by the API.

## `clean_email`

| # | Predicate |
|---|---|
| P1 | The trimmed value is non-empty |
| P2 | `@` is missing |
| P3 | The domain part has no `.` |

**V(G) = 4**

```text
trimmed value empty? --yes--> accept
        |
        no
        |
   no "@" ? --yes--> reject
        |
        no
        |
   domain has no "." ? --yes--> reject
        |
        no
      accept
```

## `clean_name`

| # | Predicate |
|---|---|
| P1 | Nothing left after strip |
| P2 | Length greater than 120 |

**V(G) = 3**

## `deal_outcome`

| # | Predicate |
|---|---|
| P1 | Title is not acceptable |
| P2 | Amount is not acceptable |
| P3 | Stage is not acceptable |
| P4 | Customer does not exist |

**V(G) = 5.** Any failed check returns `422`. A valid body for a missing customer returns `404`. Otherwise `201`.

## `list_deals` in `backend/app/routers/deals.py`

| # | Predicate |
|---|---|
| P1 | A stage query was sent |
| P2 | That stage is one of the five names |

**V(G) = 3**

```text
stage query present? --no--> return every deal
        |
       yes
        |
stage name known? --no--> 400
        |
       yes
   return that stage only
```
