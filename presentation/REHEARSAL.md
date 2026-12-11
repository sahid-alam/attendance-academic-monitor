# Presentation rehearsal pack (AAM-37)

Coordinator: Madiha Iram (S4). Target: about 8 to 9 minutes, then questions. Every member speaks and answers questions on their own part.

Use `AAM_PRESENTATION.pptx` (or the PDF as a backup). The spoken script is in `SCRIPT.md`. Speaker notes are in `SLIDES.md` and in the notes pane of the PPTX.

## Run of show

| Slides | Speaker | Time | Topic | Hand over to |
|---|---|---|---|---|
| 1 | Madiha Iram (S4) | 25 s | Title, team and who did what | Lucky |
| 2 | Lucky Dhawan (S1) | 45 s | Problem, users, scope, main scenario | Madiha |
| 3 to 4 | Madiha Iram (S4) | 1 min 25 s | Scrum model and why, WBS, Gantt, top risks | Swati |
| 5 to 7 | Swati (S2) | 2 min | DFD Level 0 and 1, Level 2 with balancing, architecture | Lucky |
| 8 | Lucky Dhawan (S1) | 1 min | Sequence and state transitions | Sahid |
| 9 to 10 | Sahid Alam (S3) | 2 min 10 s | Live demo of the main scenario, Jira and GitHub | Lucky |
| 11 | Lucky, then Madiha | 55 s | Ethics, not built yet, questions | all |

Total about 8 min 40 s. If the faculty gives less time, shorten slide 5 and slide 10 first. Do not rush the demo.

The full spoken script is in `SCRIPT.md`.

## Short script per speaker

### Lucky Dhawan (S1 Requirements & Analysis)

- Slide 2: attendance and marks live in different places, so a struggling student is found only at the eligibility check. Five users. Name what is out of scope. Read the five scenario steps, we follow them all the way through.
- Slide 8, left: the sequence. Checks first: error if the faculty does not teach the class, edit page if the date and period exist, locked after 48 hours. Then recalculate %, apply rules, alert the mentor only if the status changed.
- Slide 8, right: Normal to Warning at 65 to 74.99%. To At-Risk below 65%, a test below 40%, or behind in 2 or more courses. Mentor opens a case: Under Intervention. Closes it: Resolved. Next evaluation puts the student back to Normal or At-Risk.
- Slide 11: a flag starts a conversation, not a penalty. Only the student, mentor and HOD see the label. Each flag stores the rule and the value. Parents only if the student agrees. The demo has no real login.

### Swati (S2 Design & Database)

- Slide 5: Level 0 is one process with five users and no data stores. Level 1 has six processes and seven data stores. Outside flows match Level 0, that is the balancing check.
- Slide 6: 4.1 fetch, 4.2 apply rules, 4.3 compare and update flag, 4.4 alert only on change. Point at the balancing table. The data dictionary defines every flow and store, for example attendance % = (P + L) / total sessions x 100.
- Slide 7: three layers. The diagram shows the target setup on MySQL, the demo runs the same tables on SQLite. Bottleneck: many faculty submitting at once and email sent while the user waits. Fix: a background queue.

### Sahid Alam (S3 Development & Testing)

- Slide 9 (live): Dr. R. Sharma takes the CS501 register, marks Diya Patel absent, submits. Message shows 1 newly flagged. Diya goes from 80% to 72.73%, Warning. Switch to Prof. P. Verma, dashboard shows the alert with its reason, Review opens her record, open a Remedial class case (Under Intervention), close it (Resolved). 26 tests pass.
- Slide 10: Jira epics and tasks labelled S1 to S4, two sprints, linked to GitHub. Branch per piece of work, Jira key in every commit and PR title. PRs #3, #4 and #5 approved by a teammate.

### Madiha Iram (S4 Project Management & Documentation)

- Slide 1: introduce all four members and point at the "What they did" column.
- Slide 3: Sprint 1 19 to 22 Nov, Sprint 2 23 to 26 Nov. Switched from Incremental on 19 Nov because six weeks did not fit. Review before code. Waterfall left no time to fix late design mistakes.
- Slide 4: 23 work packages, six milestones, critical path. Four risks scored 9. Late documents did happen and we kept the baseline dates.
- Slide 11, end: what is not built yet, then open questions and pass each one to the right person.

## Before the run

- Run the tests from `src/`: `../.venv/bin/python -m unittest -v`. Expect 26 passing.
- Reset the database from `src/`: `../.venv/bin/flask --app app init-db`, so Diya starts at 80% in CS501. Then `../.venv/bin/flask --app app run`. Use a date and period that is not already recorded.
- Open the app at 127.0.0.1, the Jira board and the GitHub repo in separate tabs. Close anything with account settings or email.
- Check that the diagrams are readable on the actual projector. Keep `diagrams/fig-07-sequence.png` open, the sequence is small on slide 8.
- If the demo fails, say so, talk through the two screenshots on slide 9 and carry on.

## Likely viva questions

| Question | Who | Short answer |
|---|---|---|
| Why Scrum and not Waterfall? | Madiha | The deadline left two short sprints. Scrum gave a review before coding and daily visibility of blockers. Waterfall leaves no time to fix a design mistake found while coding |
| You planned Incremental first. Why change? | Madiha | The Incremental plan needed about six weeks. On 19 Nov we had one week, so we moved to two sprints. Each sprint still gives an increment |
| What is on the critical path? | Madiha | SRS, design, attendance, marks and risk, tests, report, slides, rehearsal, submission |
| Which risks actually happened? | Madiha | Late documents (R9) and the build slipping a day (R3). We kept the baseline dates and did not backdate |
| How do Level 1 and Level 2 balance? | Swati | Process 4.0 has inputs from 2.0, 3.0, D3, D4, D5 and D6, and outputs to D6 and 5.0. Level 2 has the same set across 4.1 to 4.4, shown in the table on the diagram |
| What is in the data dictionary? | Swati | Every flow, store and element with its structure, for example attendance_entry = session_id + student_id + status |
| Which database do you use? | Swati | The diagram shows the target setup on MySQL, and schema_mysql.sql is ready. The demo runs the same tables on SQLite so it works on one laptop |
| What is the bottleneck? | Swati | Many faculty submitting at the end of a period, and email sent while the user waits. A background queue and indexes fix it |
| Why does an alert fire only on a change? | Lucky | So the mentor is not spammed every class. 4.3 compares with the current status and 4.4 alerts only if it changed |
| What happens after Resolved? | Lucky | The next evaluation puts the student back to Normal if every rule is clear, or At-Risk if a rule still fires |
| Can a status change while Under Intervention? | Lucky | No. New entries do not change it while the mentor is in charge, until the case is closed |
| Where do 75, 65 and 40 come from? | Lucky | 75% is a common university exam rule, 65 to 74.99% is the usual condonable band, 40% for tests is our own assumption. All are rows in risk_rules so the HOD can change them |
| Is the login secure? | Sahid | No. The demo uses an identity picker on localhost with synthetic data. Real login with hashed passwords and HTTPS is listed as not built yet |
| How do you know it works? | Sahid | 26 automated tests pass. They cover the % formula, duplicates, the 48 hour lock and audit log, every risk rule, threshold changes, recovery, the case cycle and the 403 check |
| What does Late count as? | Sahid | Attended. attendance % = (P + L) / total sessions x 100 |
| Can faculty see who is At-Risk? | Sahid | No. Only the student, their mentor and the HOD see the label |
| How is Jira linked to GitHub? | Sahid | The GitHub for Atlassian app. A commit or PR with the Jira key in its title shows up inside that task |
| Did everyone contribute? | Madiha | Yes. Each role owns its Jira tasks and files, see the table on slide 1. Commit counts differ because code lands in many small commits and documents in a few big ones |
| Were pull requests reviewed? | Sahid | PRs #3, #4 and #5 were approved by a teammate. The first two and the planning PR were merged without a formal review |

## Rehearsal record (fill in after the run)

| Field | Notes |
|---|---|
| Date and time | |
| Who attended | |
| Total time | |
| Time per speaker | |
| Demo worked? | |
| Questions we could not answer well | |
| Fixes and who does them | |
