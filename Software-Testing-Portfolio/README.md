# Software Testing Portfolio — Customer Relationship Management

**Subject:** Software Testing  
**Activity:** Online Portfolio on GitHub  
**Marks:** 20  
**Application:** Customer Relationship Management (CRM) System  
**Date of execution:** 25 November 2026

| Student | USN | Role |
|---|---|---|
| Shashwath Prabhu | 1MS23IS113 | Test analyst. Requirements, test plan, black-box cases |
| Roshan Sharma | 1MS23IS104 | Test engineer. White-box analysis, API results, defect reports |
| Saravanan S | 1MS23IS112 | Automation and QA. UI automation, load run, final report |

The site was on http://127.0.0.1:3001 and the API on http://127.0.0.1:8001. Data is a local SQLite file.

## What was executed

| Suite | Tool | Result |
|---|---|---|
| Equivalence, boundary, decision table, state transition, basis paths, adversarial | `testing/run_http_cases.py` | 36 cases, 36 passed |
| UI | Taiko 1.4.3, `testing/ui/run.js` | 5 scenarios, 5 passed |
| Validator and decision contracts | CrossHair 0.0.114 | 15 contracts confirmed |
| Generated API coverage | Schemathesis 4.34.2 | 14 operations, 4 passed, 10 failed |
| Load | Vegeta 12.13.0 | Health and customer list both 100% when run alone |

## Folder map

```text
Software-Testing-Portfolio/
├── README.md
├── 01_Requirements/Requirements_Analysis.md
├── 02_Test_Plan/Test_Plan.md
├── 03_Black_Box_Testing/
├── 04_White_Box_Testing/
├── 05_API_Testing/API_Test_Results.md
├── 06_Automation_Testing/README.md
├── 07_Defect_Reports/Bug_Report.md
├── 08_Test_Reports/Final_Test_Report.md
├── 09_Evidence/screenshots/
└── reflections/Team_Learning_Reflection.md
```

Raw logs are in `testing/results/`.
