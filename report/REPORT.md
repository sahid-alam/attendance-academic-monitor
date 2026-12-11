# Team, Roles and Links {.unnumbered}

| Role | Member |
|----------------------------------------------|----------------------------------------------|
| S1 Requirements & Analysis | Lucky Dhawan |
| S2 Design & Database | Swati Agarwal |
| S3 Development & Testing | Sahid Alam |
| S4 Project Management & Documentation | Madiha Iram |

**Course:** Software Engineering and Project Management (BCS501). **Date:** December 2026. All data in this report and the repository is synthetic.

**Jira:** https://sahidsworkspace-39968046.atlassian.net/jira/software/projects/AAM/boards/2

**GitHub:** https://github.com/sahid-alam/attendance-academic-monitor

## Contents {.unnumbered}

TOC_PLACEHOLDER

# 1. Introduction

## 1.1 Problem statement

Most colleges mark attendance in paper registers and keep internal marks in separate spreadsheets. Nobody looks at the two together, so a struggling student is usually found only when exam eligibility is checked at the end of the semester. By then it is too late for a mentor to help.

The Online Student Attendance & Academic Monitoring System (AAM) keeps attendance and marks in one place. It recalculates a student's attendance % after every class, checks it against risk rules and alerts the student's mentor when the status gets worse. The mentor then opens a case and follows it until the student recovers.

## 1.2 Objectives

1. Record attendance (Present, Absent, Late) and internal marks in one web app.
2. Recalculate attendance % after every entry.
3. Flag students early with rule-based statuses: Normal, Warning and At-Risk.
4. Keep thresholds in a database table so the HOD can change them without code.
5. Alert the mentor with the reason for each flag and track the follow-up to closure.
6. Show a risk status only to the student, their mentor and the HOD.

## 1.3 Scope

**In scope:** a web app for five roles (Admin, Faculty, Mentor, HOD, Student), attendance per class with a 48-hour edit window and an audit log, internal marks, rule-based risk flags, in-app and email alerts, mentor cases, an HOD view with CSV export and a student self-service page.

**Out of scope:** biometric or RFID attendance, fees and timetables, end-semester results, machine-learning predictions, a mobile app and SMS.

## 1.4 Stakeholders

| Stakeholder | What they need |
|------------------------------|----------------------------------------------------------------------|
| Faculty | Quick attendance and marks entry, a short window to fix mistakes |
| Mentor | Early alerts about their mentees, the reason for each flag, a place to log cases |
| HOD | A department view, editable thresholds, an audit trail |
| Student | Their own attendance %, marks, status and classes still needed |
| Admin | One place to set up users, courses, sections and enrolments |
| Parent | A notice only if the student opts in. No login |

: Table 1. Stakeholders

# 2. Requirements

## 2.1 Functional requirements

S1 reviewed how attendance is tracked today and what existing tools offer [4], [5], [6]. Many Indian universities require 75% attendance for exams [1], [3], and 65 to 74.99% is often condonable [2]. The 40% test cutoff is our own choice. All three are stored as data.

| ID | Requirement | Actor | Priority | Built |
|--------|----------------------------------------------------------|------------|-----------|------------|
| FR1 | Login and role-based access on every route | All | High | Partly |
| FR2 | Manage users, courses, sections and enrolments | Admin | High | No |
| FR3 | Create a class session | Faculty | High | Yes |
| FR4 | Mark attendance P, A or L | Faculty | High | Yes |
| FR5 | 48-hour edit window, then the session locks | Faculty, HOD | High | Partly |
| FR6 | Define assessments with a maximum mark | Faculty | High | Yes |
| FR7 | Enter or upload marks | Faculty | High | Partly |
| FR8 | Recalculate attendance % after every entry | System | High | Yes |
| FR9 | Evaluate the risk rules | System | High | Yes |
| FR10 | Notify mentor and student when the status changes | System | High | Partly |
| FR11 | Mentor opens and closes intervention cases | Mentor | Medium | Yes |
| FR12 | Student portal with a deficit calculator | Student | High | No |
| FR13 | HOD dashboard and CSV export | HOD | Medium | Partly |
| FR14 | Change thresholds without code | HOD, Admin | Medium | Partly |
| FR15 | Audit log for every attendance and marks change | System | High | Yes |

: Table 2. Functional requirements and what the prototype builds (full text in requirements/SRS.md)

Section 8.2 explains the Partly and No rows. The use case diagram in diagrams/fig-06-use-case.png has one use case per requirement.

## 2.2 Non-functional requirements

| Area | Requirement |
|----------------------|------------------------------------------------------------------------------|
| Security | Hashed passwords, server-side role checks, HTTPS, parameterised SQL, no secrets in Git |
| Privacy | Students see only their own records, mentors only their mentees |
| Performance | Saving attendance for 60 students, with the risk check, under 2 seconds |
| Usability | Works from 360 px wide. WCAG 2.1 AA contrast, keyboard use and labels [10] |
| Reliability | No duplicate on a double submit. A failed email never undoes a save |
| Maintainability | Thresholds stored as data. Code split into routes, services and data |

: Table 3. Non-functional requirements

## 2.3 Assumptions

1. The 75% and 40% thresholds are defaults and can be changed.
2. Each course section has one faculty member.
3. The college provides the student list and the Admin imports it.
4. An SMTP server is available for email in production.
5. Only synthetic data goes in the repository, because it is public.

# 3. Selected Process Model

We used Scrum [7] with two four-day sprints. Each sprint has planning, daily updates, a review and a retrospective, and ends with an increment.

![Figure 1. Process model: Agile Scrum with two sprints](../diagrams/fig-09-process-model.png){width=4.8in}

| Sprint | Dates | Goal | Increment |
|------------|----------------|------------------------------|------------------------------------------|
| Sprint 1 | 19 to 22 Nov 2026 | Requirements, design and plan | SRS, DFDs, data dictionary, sequence and state models, WBS, Gantt chart, risk register |
| Sprint 2 | 23 to 26 Nov 2026 | Build, test and document | Working prototype, passing tests, deployment guide |

: Table 4. Sprints and planned increments

**Why Scrum.** We first planned an Incremental model over about six weeks. On 19 November we switched to Scrum because the deadline left eight days. Two sprints gave us a review of the design before coding started, and the Jira board showed blockers every day. Waterfall was rejected because a design mistake found during coding would leave no time to fix it. Each sprint still ends with an increment, so the incremental idea is kept.

**How we applied it.** Sprint planning used two Jira sprints with goals. Daily updates went through the team WhatsApp group and the board. Reviews happened as pull request reviews on GitHub. We kept no written minutes of reviews or retrospectives.

# 4. Project Plan

## 4.1 Work breakdown structure

| WBS | Work package | Owner | Due | Depends on |
|----------|------------------------------------------------------|---------------|---------------|---------------|
| 1.1 | Problem, scope, actors and objectives | S1 | 20 Nov | None |
| 1.2 | SRS, use cases and traceability | S1 | 21 Nov | 1.1 |
| 1.3 | Stakeholder and background survey | S1 | 21 Nov | 1.1 |
| 2.1 | Scrum process diagram | S4 | 20 Nov | 1.1 |
| 2.2 | Process model justification | S4 | 20 Nov | 2.1 |
| 3.1 | Work breakdown structure | S4 | 20 Nov | 1.1 |
| 3.2 | Gantt chart and milestones | S4 | 21 Nov | 3.1 |
| 3.3 | Risk register | S4 | 21 Nov | 3.1 |
| 3.4 | Board tracking and review evidence | S4 | 26 Nov | 3.1 |
| 4.1 | Architecture, ER diagram and schema | S2 | 22 Nov | 1.2 |
| 4.2 | DFD Levels 0, 1, 2 and data dictionary | S2 | 22 Nov | 1.2 |
| 4.3 | Sequence and state models | S1 | 22 Nov | 4.1, 4.2 |
| 5.1 | Attendance module | S3 | 23 Nov | 4.1 |
| 5.2 | Marks and risk evaluation | S3 | 24 Nov | 5.1, 4.3 |
| 5.3 | Mentor intervention and notification | S3 | 24 Nov | 5.2 |
| 5.4 | Test suite and test case table | S3 | 25 Nov | 5.1 to 5.3 |
| 6.1 | Ethics analysis | S1 | 24 Nov | 1.2 |
| 6.2 | Professional responsibility statement | S4 | 24 Nov | 6.1 |
| 7.1 | Deployment guide | S4 | 25 Nov | 5.1 |
| 7.2 | Final report | S4 with all | 26 Nov | 1 to 6, 7.1 |
| 7.3 | Slides | S4 with all | 26 Nov | 7.2 |
| 7.4 | Rehearsal | All | 26 Nov | 7.3, 7.1 |
| 7.5 | Final check and submission | All | 27 Nov | 7.2 to 7.4 |

: Table 5. Work breakdown structure (baseline dates, from planning/WBS.md)

The critical path runs 1.2, 4.1 and 4.2, 5.1 to 5.4, then 7.2 to 7.5.

## 4.2 Responsibility allocation

| Role | Member | Main tasks |
|--------|--------------------|------------------------------------------------------------------------|
| S1 | Lucky Dhawan | SRS, survey, use cases, sequence and state models, ethics |
| S2 | Swati Agarwal | Architecture, ER diagram, DFDs, data dictionary, database schema |
| S3 | Sahid Alam | Attendance, marks, risk rules, mentor cases, tests |
| S4 | Madiha Iram | Process model, WBS, Gantt chart, risks, deployment guide, slides |

: Table 6. Responsibility allocation (each Jira task is labelled S1 to S4)

## 4.3 Schedule and milestones

![Figure 2. Baseline Gantt chart, 19 to 27 November 2026](../planning/gantt.png){width=5.5in}

| Milestone | Date | Gate |
|---------------|--------------------|-----------------------------------------------------------------|
| M1 | 20 to 21 Nov | Requirements and plan accepted |
| M2 | 22 Nov | Design aligned, Sprint 1 review |
| M3 | 23 Nov | Attendance module working |
| M4 | 24 Nov | Marks and risk ready for testing |
| M5 | 26 Nov | Tests, report, slides and rehearsal reviewed |
| M6 | 27 Nov | Final submission |

: Table 7. Milestones

**Actual progress.** The attendance module was merged on 20 Nov, ahead of M3. Design, schema, SRS and ethics were committed on 22 Nov, meeting M2. Marks, risk rules, mentor cases and tests landed on 25 Nov, a day after M4. The process model, WBS, Gantt chart and risk register were written on 26 Nov, after their baseline dates. We kept the original dates on the board. The college later moved the submission date. Every Jira task is Done except the rehearsal (AAM-37) and the final-stage epic (AAM-7), which close after the presentation.

## 4.4 Risks

Likelihood (L) and impact (I) are scored 1 to 3. Score = L × I, and 6 or more is high.

| ID | Risk | L × I | Owner | Response |
|--------|-----------------------------------|---------|----------|------------------------------------|
| R1 | Scope growth (biometrics, ML, SMS) | 6 | S4 | Keep to scope, put ideas in the backlog |
| R2 | A member is unavailable | 6 | S4 | Share work early, backup owner in the WBS |
| R3 | Developer bottleneck | 9 | S3 | S2 owns schema and seed data, core flow first |
| R4 | Names or DFD flows differ between documents | 4 | S2 | Cross-check schema, dictionary and DFDs |
| R5 | Pull requests overlap or tests break | 9 | S3 | Small branches, test the merged revision |
| R6 | Real data or secrets leak into the public repo | 6 | S1 | Synthetic data only, review tracked files |
| R7 | College rules differ from our thresholds | 6 | S1 | Thresholds configurable, flags advisory |
| R8 | Demo setup fails | 6 | S3 | Test a clean setup, keep screenshots |
| R9 | Documentation runs late | 9 | S4 | Map every rubric item to a file |
| R10 | A member cannot push to GitHub | 3 | S4 | Check access early |
| R11 | Demo identity picker taken for a real login | 9 | S3 | Label it as a prototype, run on localhost |
| R12 | No rehearsal before the presentation | 4 | S4 | Assign speakers, use the checklist |

: Table 8. Risk register

R9 happened and R3 partly did. We kept the baseline dates honest and finished the documents after the prototype was tested.

# 5. Software Design

## 5.1 DFD Level 0

The whole system is one process with five external entities.

![Figure 3. DFD Level 0 (context diagram)](../diagrams/fig-02-dfd-level0.png){width=6.2in}

## 5.2 DFD Level 1

Level 1 splits the system into six processes and seven data stores. Every external flow matches Level 0. The audit log is left off to keep the diagram readable. Processes 2.0 and 3.0 write to it when a recorded entry is changed.

![Figure 4. DFD Level 1](../diagrams/fig-03-dfd-level1.png){width=6.2in}

## 5.3 DFD Level 2 for process 4.0

Process 4.0 drives the main scenario. 4.1 fetches attendance % and marks, 4.2 applies the active rules from D5, 4.3 compares the result with the current status and updates the flag, and 4.4 alerts process 5.0 only if the status changed. The balancing table in the figure shows that the inputs and outputs of 4.1 to 4.4 match 4.0 at Level 1.

![Figure 5. DFD Level 2, process 4.0 Evaluate academic risk](../diagrams/fig-04-dfd-level2.png){width=6.2in}

## 5.4 Data dictionary

The full dictionary is in diagrams/data_dictionary.md, and the ER diagram is in diagrams/fig-05-er-diagram.png. Notation: `+` means and, `[ | ]` one of, `{ }` repeated, `( )` optional.

```
attendance_entry = session_id + student_id + status
status           = [ "P" | "A" | "L" ]
attendance_pct   = (count(P) + count(L)) / total_sessions x 100
mark_entry       = assessment_id + student_id + marks_obtained
test_pct         = marks_obtained / max_marks x 100
risk_rule        = rule_id + metric + operator + threshold
                   + (threshold_high) + severity + is_active
risk_flag        = flag_id + student_id + (course_id) + status
                   + { reason } + flagged_on
reason           = rule_id + actual_value
intervention     = intervention_id + flag_id + mentor_id + action
                   + (notes) + opened_on + (closed_on) + (outcome)
```

| DFD store | Tables |
|----------------------------------------|------------------------------------------------------------|
| D1 Users | users, faculty, students |
| D2 Courses / Enrolments | courses, sections, enrollments |
| D3 Attendance | class_sessions, attendance_records |
| D4 Marks | assessments, mark_entries |
| D5 RiskRules | risk_rules |
| D6 RiskFlags | risk_flags, risk_flag_reasons |
| D7 Interventions / Notifications | interventions, notifications |

: Table 9. Data stores and database tables

| Rule | Condition | Status |
|----------|-----------------------------------------------------------------|-------------------------|
| None | Attendance at least 75% and no rule fires | Normal |
| 1 | Attendance 65 to 74.99% | Warning |
| 2 | Attendance below 65% | At-Risk |
| 3 | Any internal test below 40% | At-Risk |
| 4 | Below a cutoff in 2 or more courses | At-Risk |

: Table 10. Default risk rules (rows in the risk_rules table)

## 5.5 Sequence diagram

The sequence diagram follows the main scenario: faculty submits attendance, attendance % is recalculated, a rule fires, the status changes and the mentor is notified. It also shows these alternative and error flows:

- **Access denied.** Faculty who do not teach the section get HTTP 403 and nothing is saved.
- **Session locked.** An edit more than 48 hours after the first submission is refused.
- **Edit path.** The same section, date and period updates the existing session, so no duplicate is made.
- **No status change.** No alert is raised.
- **Email failure.** The alert stays queued for a retry and the attendance save is kept.

![Figure 6. Sequence diagram: submit attendance and notify the mentor](../diagrams/fig-07-sequence.png){width=5.8in}

## 5.6 Student status state diagram

A student moves Normal → Warning → At-Risk as attendance or marks fall, and back to Normal when every rule clears. When the mentor opens a case on an At-Risk flag the status becomes Under Intervention. New entries do not change it until the mentor closes the case or the student recovers, which makes it Resolved. The next evaluation moves a Resolved student to Normal, or back to At-Risk if a rule fires again.

![Figure 7. Student status state diagram](../diagrams/fig-08-state-diagram.png){width=5.5in}

## 5.7 Architecture

The system has three layers. The **presentation** layer is server-rendered Jinja pages with Bootstrap 5 [12], so they work on phones. The **application** layer is Flask routes that call services for attendance, marks, risk and notifications, with a role check on the server for every request. The **data** layer is SQLite in development and MySQL in production, with the same schema. Attendance % and test % are SQL views, so they are never stored twice.

**Why this stack.** The team already knows Python and SQL. Flask is small and easy to learn [8]. Server-rendered pages need no separate frontend build. SQLite needs no setup for the demo.

**Deployment.** The demo runs on a laptop at 127.0.0.1 with synthetic data. In production it would run on a college server or a host such as PythonAnywhere or Render, behind HTTPS, with MySQL and daily backups.

**Scalability.** One department has a few hundred students, so one server is enough. The risk check runs only for the students in the submitted class. The likely bottlenecks are the single database when many faculty submit at the end of a period, and email sent while the user waits. The fixes are a background queue for email and indexes on student and course columns.

Figure 8 shows the target design. The prototype uses SQLite through Python's sqlite3 module and does not use SQLAlchemy, MySQL or SMTP yet.

![Figure 8. System architecture](../diagrams/fig-01-architecture.png){width=6.2in}

## 5.8 Working prototype

The prototype is in src/ and runs the main scenario on synthetic data. Dr. R. Sharma marks Diya absent in CS501 and her attendance drops from 80% to 72.73%, so she becomes Warning. She is already At-Risk in CS502 for a 35% test (rule 3), so she is now below a cutoff in two courses and rule 4 makes her At-Risk overall. Her mentor, Prof. P. Verma, sees both alerts with their reasons, opens a Remedial class case and later closes it.

The mentor's dashboard lists mentees who need action (Figure 9). A mentees page lists every mentee per course. A student's record shows open flags, attendance, marks and case history, and is where the mentor opens and closes cases (Figure 10). The HOD can see these pages but not change them. Faculty pages never show a status label. A switch-person picker stands in for a login. The screenshots show the seed data before the demo run.

There are 26 automated tests (17 unit tests and 9 page tests) and all pass. They cover the attendance formula, the 48-hour lock and audit log, every risk rule, changing a threshold without code, the case cycle and access control, including that faculty pages never show a status label. The test case table is in report/test_cases.md.

![Figure 9. Mentor dashboard with the mentees who need action and the alerts](screens-new/01-dashboard-mentor.png){width=5.1in}

![Figure 10. Student record with open flags, case forms and case history](screens-new/06-student-record.png){width=3.5in}

# 6. Tools and Collaboration

## 6.1 Jira board

Board: https://sahidsworkspace-39968046.atlassian.net/jira/software/projects/AAM/boards/2
Timeline: https://sahidsworkspace-39968046.atlassian.net/jira/software/projects/AAM/boards/2/timeline

We used Jira Free with project key AAM. There is one epic per stage (AAM-1 to AAM-7) and 30 tasks (AAM-8 to AAM-37). Each task has an owner, a role label (S1 to S4), a due date and a status, and sits in Sprint 1 or Sprint 2. The GitHub for Atlassian app links the board to the repository, so a commit or pull request with a Jira key shows up on its task.

![Figure 11. Jira timeline with one epic per stage, its owner and its dates across Sprint 1 and Sprint 2](screens-new/jira-timeline.png){width=6.2in}

## 6.2 GitHub repository

Repository: https://github.com/sahid-alam/attendance-academic-monitor

| Folder | Contents |
|--------------------|--------------------------------------------------------------------------------|
| requirements/ | SRS, survey, use cases, sequence and state models, ethics table |
| planning/ | Process model, WBS, Gantt chart, risk register, project plan |
| diagrams/ | All diagrams and the data dictionary |
| src/ | Flask app, schema, synthetic seed data, tests |
| report/ | Test cases, deployment guide, screenshots, this report |
| presentation/ | Slides, demo script, rehearsal notes |

: Table 11. Repository layout

Our rules were one branch per piece of work, a Jira key at the start of every commit and pull request title, a teammate review before merging to main, and synthetic data only. The review rule was not followed from the start. Pull requests #1, #2 and #16 were merged without a recorded review, while #3, #4 and #5 were approved by a teammate. The repository is public. The Jira board is in the team's workspace, and the evaluator can be added as a viewer.

![Figure 12. Commit history on main with Jira keys in the titles](evidence/github-02-commits.png){width=4.5in}

## 6.3 Contribution evidence

| Member | Role | Jira keys in their commits | Commits |
|--------------------|------------------------------|-----------------------------------|---------------|
| Lucky Dhawan | S1 Requirements & Analysis | AAM-1, 4, 7, 10, 11, 12 | 4 |
| Swati Agarwal | S2 Design & Database | AAM-19 to AAM-24 | 4 |
| Sahid Alam | S3 Development & Testing | AAM-14, 28 to 31, 37 | 16 |
| Madiha Iram | S4 Project Management & Documentation | AAM-13 to 17, 33 to 37 | 6 |

: Table 12. Contribution evidence (git shortlog across all branches, 10 Dec 2026)

Commit counts are not a measure of effort. Design and documents land in a few large commits, code in many small ones. The board shows each person's tasks and status.

# 7. Ethical and Professional Considerations

## 7.1 Ethical issues, impact and mitigation

| Issue | Impact | Mitigation |
|------------------|---------------------------|-------------------------------------|
| Privacy of records | Exposed marks can embarrass a student or lead to unfair treatment | Server-side role checks. Mentors see only their mentees, students only their own records (student pages designed) |
| Consent and data minimisation | Students may not know what is kept, or for how long | Only attendance, marks and status are kept. Privacy notice at first login, records archived after the semester (designed). In line with the DPDP Act, 2023 [11] |
| Parent alerts | Sharing an adult's data without consent | Opt-in and off by default (consent field in the schema) |
| Stigma of the At-Risk label | Staff or classmates may treat a flagged student differently | Status shown only to the student, mentor and HOD. A test checks that faculty pages show no label |
| Accuracy and fairness of flags | A wrong mark or an approved absence can flag a student wrongly | Each flag stores the rule and the value. Edits allowed for 48 hours and logged. A mentor reviews before any action. Approved leave is designed |
| Security | A breach could expose or change records | Parameterised SQL, safe cookies, no secrets in Git. Hashed passwords and HTTPS before real use [9] |
| Accessibility | Screen-reader and small-phone users left out | Labelled fields, WCAG 2.1 AA contrast, layouts from 360 px [10]. Not formally audited |
| Intellectual property | Unlicensed code or assets | Flask (BSD) and Bootstrap (MIT) only, sources cited, LICENSE file in the repository |

: Table 13. Ethics analysis

## 7.2 Professional responsibility

Every member understands the whole project and shares responsibility for it. The risk rules are fixed thresholds, not predictions. A flag is a prompt for a mentor to talk to the student, never an automatic penalty. The demo has no real login, so it must only run on localhost with synthetic data until login, password hashing and HTTPS are built. We have not checked the DPDP Act clause by clause, so a college using real data should get legal advice first.

# 8. Conclusion and References

## 8.1 Summary

We designed a system that brings attendance and marks together and flags students early enough for a mentor to help. Over two Scrum sprints we produced the SRS, DFDs, data dictionary, sequence and state models, the project plan and a working prototype of the main scenario. Work was tracked on Jira and in a public GitHub repository, with Jira keys in every work commit and pull request title.

## 8.2 Limitations

These parts are designed but not built:

- Real login and password hashing. The demo uses a switch-person picker
- Email sending. The app creates in-app alerts only. The email rows in the sample data show the planned format and the retry status, but no email is actually sent
- The student portal and deficit calculator
- Admin screens and CSV import. Data comes from a seed file
- CSV export, a threshold settings page and an HOD override for locked sessions
- Search and pagination on the mentees page, and an edit window for marks
- MySQL, HTTPS and production deployment. The prototype runs on SQLite

The team was also new to Scrum, and four-day sprints are too short to measure velocity.

## 8.3 References

[1] "UGC attendance guidelines and Gujarat University's policy," Bhatt & Joshi Associates. https://bhattandjoshiassociates.com/ugc-guidelines-on-attendance-and-gujarat-universitys-policy/

[2] University of Kerala, "Condonation rules." https://www.keralauniversity.ac.in/pdfs/news/Condonation1602068779.pdf

[3] NIT Kurukshetra, "Revised attendance rules (UG/PG 2024-25)." https://nitkkr.ac.in/wp-content/uploads/2024/11/Revised-Attendance-Rules-as-per-UG-PG-Regulations-for-appearing-in-the-End-Semester-Examination-from-Academic-Year-2024-25-onwards.pdf

[4] Classter, "Early-warning system launch." https://www.classter.com/blog/edtech/early-warning-system-launch/

[5] Ken42, "How to identify at-risk students." https://ken42.com/blog/how-to-identify-at-risk-students-using-predictive-analytics

[6] "Transparent early-warning framework," arXiv:2412.09483. https://arxiv.org/pdf/2412.09483v1.pdf

[7] K. Schwaber and J. Sutherland, "The Scrum Guide," 2020. https://scrumguides.org/scrum-guide.html

[8] Pallets, "Flask documentation." https://flask.palletsprojects.com/

[9] OWASP Foundation, "OWASP Top 10." https://owasp.org/www-project-top-ten/

[10] W3C, "Web Content Accessibility Guidelines (WCAG) 2.1." https://www.w3.org/TR/WCAG21/

[11] KS&K, "DPDP compliance for schools and EdTech." https://ksandk.com/md/data-protection-and-data-privacy/dpdp-compliance-for-schools-and-edtech/

[12] Bootstrap, "Bootstrap 5 documentation." https://getbootstrap.com/docs/5.3/

Tools and libraries: Flask (BSD), Bootstrap 5 (MIT), SQLite, Jira, GitHub, diagrams.net and Python matplotlib for diagrams.

# Appendix. Course Completion Certificates {.unnumbered}

All four team members completed the Software Engineering course on Infosys Springboard. The certificates are in role order: Lucky Dhawan (S1), Swati Agarwal (S2), Sahid Alam (S3) and Madiha Iram (S4).

![Figure 13. Infosys Springboard Software Engineering course completion certificates](screens-new/certificates.jpg){width=6.5in}
