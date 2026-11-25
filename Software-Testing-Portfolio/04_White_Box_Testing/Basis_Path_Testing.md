# Basis path testing

## Paths through `list_deals`

These three paths are the basis for V(G) = 3. They were executed over HTTP. Log: `testing/results/http-cases.txt`.

| Path | Request | Expected | Actual | Result |
|---|---|---|---|---|
| BP-01 | `GET /api/deals` | 200, a list | 200 | Pass |
| BP-02 | `GET /api/deals?stage=won` | 200, every row is won, including the deal just moved | 200, 2 won rows | Pass |
| BP-03 | `GET /api/deals?stage=archived` | 400 | 400 | Pass |

## Paths through `clean_email`, `clean_name`, and `deal_outcome`

CrossHair confirmed every contract in `testing/whitebox/contracts.py`. The command exited 0. Each line below was "Confirmed over all paths."

| Contract | Path |
|---|---|
| `blank_name_is_rejected` | `clean_name`, P1 true |
| `name_of_length_120_is_kept` | length on the allowed edge |
| `name_of_length_121_is_rejected` | `clean_name`, P2 true |
| `empty_email_is_allowed` | `clean_email`, P1 false |
| `dotted_email_is_allowed` | `clean_email`, all predicates false after a non-empty value |
| `email_without_at_is_rejected` | P2 true |
| `email_without_dot_is_rejected` | P3 true (`nila@field`) |
| `lead_status_is_known` | status in the set |
| `vip_status_is_rejected` | status outside the set |
| `amount_around_zero` | integers -1, 0, and 1. True only for 0 and 1 |
| `won_stage_is_known` | stage in the set |
| `archived_stage_is_rejected` | stage outside the set |
| `note_of_length_500_is_kept` | body on the allowed edge |
| `note_of_length_501_is_rejected` | body over 500 |
| `deal_decision` | all 16 boolean combinations of the four conditions |

No contract was left "Not confirmed."
