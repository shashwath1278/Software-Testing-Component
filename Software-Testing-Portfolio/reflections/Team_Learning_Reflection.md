# Team learning reflection

**Team:** Shashwath Prabhu (1MS23IS113), Roshan Sharma (1MS23IS104), Saravanan S (1MS23IS112)

We tested the CRM that this folder actually runs, on ports 3001 and 8001, and we wrote down the numbers the tools printed.

Shashwath Prabhu kept the requirements, the test plan, and the black-box tables. Roshan Sharma kept the control-flow graphs, the CrossHair contracts, the Schemathesis reading, and the defect report. Saravanan S kept the Taiko scenarios, the screenshots, the Vegeta runs, and this report.

The split that mattered was the technique, not the tool name. A blank name, a 121-character name, a deal decision, and a stage change are different reasons to pick an input. Schemathesis, Taiko, CrossHair, and Vegeta only executed those choices.

Two results were easy to misread, so we left both in the report. Schemathesis failed 10 operations, but a quiet repeat of the same URLs returned 404 and 422, which is what the handlers are written to do. The 500s appeared when Vegeta and Schemathesis overlapped, and the log named a SQLite connection used on the wrong thread. The customer list at 20 requests/second, run by itself, was 200 of 200. We did not turn the overlapping 500s into a claim that a single customer request is broken, and we did not hide them either.

The cases we created were removed afterwards. Portfolio Tester, the extra note, and the temporary deals are not part of the sample data a demonstrator sees. The screenshots still show them.
