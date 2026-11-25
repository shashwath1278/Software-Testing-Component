# Requirements analysis

The requirements are the ones the running CRM enforces.

| ID | Requirement |
|---|---|
| FR-01 | The dashboard shows customer count, lead count, open deals, pipeline value, won value, stage counts, and recent follow-ups |
| FR-02 | A customer has a name, optional email, phone, and company, and a status of lead, active, or inactive |
| FR-03 | A blank name is rejected. A name longer than 120 characters is rejected |
| FR-04 | An empty email is allowed. A non-empty email must contain `@` and a dot in the domain |
| FR-05 | Customers can be searched by name, company, or email. The search value is data, not SQL |
| FR-06 | A missing customer id returns 404 on read and on delete |
| FR-07 | A deal belongs to an existing customer, has a title, a non-negative amount, and a stage of new, qualified, proposal, won, or lost |
| FR-08 | A deal can move from new to qualified, to proposal, to won, and from new to lost. An unknown stage name is rejected |
| FR-09 | Deleting a customer deletes that customer's deals and follow-ups |
| FR-10 | A follow-up is a call, email, meeting, or note, with a body of 1 to 500 characters |
| FR-11 | The deal list can be returned whole or filtered by one known stage. An unknown stage filter returns 400 |
| NFR-01 | `GET /` and `GET /api/customers` answer at 20 requests/second |
| NFR-02 | Status codes the handlers return are the ones OpenAPI lists |

## Modules

1. Customers
2. Deals
3. Follow-ups (activities)
4. Dashboard
