# Live demo script (S3, slide 6)

This is the main scenario from the plan, run live on `main`: faculty submits attendance → attendance % recalculated → risk rule fires → status changes → mentor notified. Then the mentor takes the case through Under Intervention to Resolved.

It takes about 2 minutes. Screenshots of every step are in `report/evidence/` as a backup.

## Before the presentation

```bash
cd src
../.venv/bin/python -m unittest          # 22 tests should pass
../.venv/bin/flask --app app init-db     # fresh synthetic data, resets everything
../.venv/bin/flask --app app run
```

Open http://127.0.0.1:5000 and keep the terminal with the test output in the next tab.
Run `init-db` again before each rehearsal, because the demo changes the data.

## Steps

| # | Do | Say |
|---|---|---|
| 1 | Pick **Dr. R. Sharma**, click Switch | There is no real login yet, this picker stands in for it |
| 2 | Open **CS501** | Diya is at 80%, so shes Normal here |
| 3 | Leave todays date and period 1, click **Take attendance** | |
| 4 | Mark **Diya Absent**, everyone else Present, then Submit | |
| 5 | Point at the green message and Diyas row | 8 of 11 classes, so 72.73%. "1 newly flagged", but the faculty doesnt see her label, only the mentor and the student do (ethics) |
| 6 | Switch to **Prof. P. Verma** | Hes Diyas mentor |
| 7 | Point at the two newest notifications and the mentees table | The thresholds come from the `risk_rules` table, nothing is hardcoded. 72.73% is in the 65–74.99 band, so Warning in CS501. She already had 35% in a CS502 test, so now shes below a cutoff in 2 courses, which makes her At-Risk |
| 8 | On the "2 or more courses" row, pick **Remedial class**, type a note, click **Open case** | **State transition:** At-Risk → Under Intervention. Only an At-Risk flag can be opened, the Warning row has no button |
| 9 | Type an outcome, click **Close case** | Under Intervention → Resolved. The row leaves the list. If a student recovers on their own, the case closes by itself |

## Questions we might get

- **What happens on a second submit for the same class?** It opens the edit page instead. Edits are allowed for 48 hours and every change goes into `audit_log`.
- **Can another faculty member mark CS501?** No, they get a 403. Theres a test for it.
- **Why is the mentor alert in-app only?** Email (SMTP) isnt built yet, its listed under limitations.
- **How do you know the numbers are right?** The same scenario is a unit test (`test_risk.py`), along with 21 other tests. See `report/test_cases.md`.

## If the demo breaks

Say so, then show the screenshots in `report/evidence/` (app-01 to app-07) and the passing test run. Dont pretend a screenshot is live.
