# Equivalence class partitioning

One input stands for a set that should get the same outcome. Log: `testing/results/http-cases.txt`.

| ID | Class | Representative | Expected | Actual | Result |
|---|---|---|---|---|---|
| EC-01 | Valid list | `GET /api/customers` | 200 and the seed includes Meera Iyer | 200, 6 customers | Pass |
| EC-02 | Search hit | `q=Meera` | Only Meera Iyer | 200, one row | Pass |
| EC-03 | Search miss | `q=zzzz-no-such` | Empty list | 200, `[]` | Pass |
| EC-04 | Valid customer | Nila Rao, `nila@field.example`, status active | 201 | 201, status active | Pass |
| EC-05 | Blank name | name `"   "` | 422 | 422 | Pass |
| EC-06 | Email that is not an address | email `nope` | 422 | 422 | Pass |
| EC-07 | Unknown status | status `vip` | 422 | 422 | Pass |
| EC-08 | Missing customer | `GET /api/customers/99999` | 404 | 404 | Pass |
| EC-09 | Valid deal | title Spring catalog, amount 25000, stage new | 201 | 201 | Pass |
| EC-10 | Deal for nobody | customer id 99999 | 404 | 404 | Pass |
| EC-11 | Valid follow-up | kind `call` | 201 | 201 | Pass |
| EC-12 | Unknown follow-up kind | kind `fax` | 422 | 422 | Pass |

EC-04 and the rows it created were deleted at the end of the suite (ST-06).
