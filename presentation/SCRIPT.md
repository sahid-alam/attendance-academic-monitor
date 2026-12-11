# Presentation script

Team AAM, Online Student Attendance & Academic Monitoring System.
11 slides, about 8 to 9 minutes. Each person talks about their own work.

| Speaker | Role | Slides | Time |
|---|---|---|---|
| Madiha Iram | S4 Project Management & Documentation | 1, 3, 4, end of 11 | about 2 min 10 s |
| Lucky Dhawan | S1 Requirements & Analysis | 2, 8, 11 | about 2 min 20 s |
| Swati | S2 Design & Database | 5, 6, 7 | about 2 min |
| Sahid Alam | S3 Development & Testing | 9, 10 | about 2 min 10 s |

---

## Who did what

This is also the table on slide 1. Say it in your own words if ma'am asks "what did you do".

**Lucky Dhawan (S1, Requirements & Analysis)**
- Problem statement and scope
- Stakeholders
- Requirement survey
- SRS document
- Use case diagram
- Sequence diagram with the error flows
- Student status state diagram
- Ethics issue and mitigation table

**Swati (S2, Design & Database)**
- Architecture diagram
- ER diagram and database schema
- DFD Level 0, Level 1 and Level 2
- Data dictionary

**Sahid Alam (S3, Development & Testing)**
- GitHub repo setup and README
- Jira board setup
- Attendance module (take and edit attendance, 48 hour lock, audit log)
- Marks module
- Risk rule engine (rules read from the risk_rules table)
- Web pages: dashboard, class page, register, marks entry, mentees list, student record
- 26 automated tests

**Madiha Iram (S4, Project Management & Documentation)**
- Process model diagram and justification (Agile Scrum)
- WBS, Gantt chart and risk register
- Professional responsibility statement
- Final report
- Slides
- Deployment document

---

## Slide 1. Title and team (Madiha)

Good morning ma'am. We are team AAM.
Our project is an Online Student Attendance and Academic Monitoring System.
I am Madiha, I handled project management and documentation.
The table shows what each of us did.
Lucky did requirements and analysis.
Swati did the design and the database.
Sahid built and tested the prototype.
Each of us will present our own part. Lucky will start with the problem.

## Slide 2. The problem (Lucky)

Right now attendance and marks are kept in different places, and nobody looks at them together.
So a student who is slipping is noticed only at the end of the semester. By then its too late for a mentor to help.
Our system puts attendance and internal marks in one place and warns the mentor early.
We have five users. Faculty enters attendance and marks. The mentor follows up with the student. The HOD watches the department and sets the limits. The student sees their own record. The admin sets things up.
We kept biometrics, machine learning, fees and a mobile app out of scope.
The box on the right is our main scenario. We follow this one story through every diagram and the demo.
Over to Madiha for the process model.

## Slide 3. Process model (Madiha)

We used Agile Scrum with two short sprints.
Sprint 1, 19 to 22 November, was requirements, design and the plan.
Sprint 2, 23 to 26 November, was building, testing and the report.
Each sprint ended with a review and gave us something working.
We first planned an Incremental model, but on 19 November we saw we did not have six weeks, so we moved to Scrum.
Scrum gave us a review before coding and showed blockers every day.
We did not pick Waterfall because if we found a design mistake while coding, there would be no time left to fix it.

## Slide 4. Plan, schedule and risks (Madiha)

We broke the work into 23 work packages across the seven stages. Each one has an owner, a due date and what it depends on.
The Gantt chart shows the schedule from 19 to 27 November with six milestones.
The critical path goes from the SRS, through design, build and testing, to the report.
Our risk register has twelve risks, scored by how likely they are and how bad they would be. These four scored highest.
Two of them did happen. Some documents ran late, and marks and risk came in a day after the milestone.
We kept the original dates on the board. We did not change them to look on time.
Now Swati will explain the design.

## Slide 5. DFD Level 0 and Level 1 (Swati)

On the left is the context diagram. The whole system is one process, and the users are outside it.
Faculty sends attendance and marks in and gets a class summary back.
The mentor gets risk alerts and sends back intervention notes.
The HOD sets the limits and gets reports.
On the right, Level 1 breaks the system into six processes and seven data stores.
Attendance and marks go into process 4.0. It checks the risk using the rules stored in D5 and saves flags in D6.
Process 5.0 then sends the alerts and handles the mentor cases.
The outside flows match Level 0 exactly. That is the balancing check.
Process 4.0 is the most important one for our scenario, so we expanded it in Level 2.

## Slide 6. DFD Level 2 (Swati)

Here process 4.0 is split into four steps.
4.1 gets the attendance percentage and the marks.
4.2 applies the active rules.
4.3 compares the result with the current status and updates the flag.
4.4 raises an alert, but only if the status really changed.
The table at the bottom shows every input and output still matches 4.0 in Level 1.
Our data dictionary defines every flow and store. For example, it gives the attendance formula, where Late counts as present.

## Slide 7. Architecture (Swati)

We used three layers.
The pages are made on the server using Flask and Bootstrap, so there is no separate frontend.
The Flask routes call small parts for attendance, marks, risk and notifications.
The diagram shows our target setup with MySQL. For the demo we run the same tables on SQLite, so it works on one laptop.
We chose Flask because it is small and our team already knew Python and SQL.
One department has a few hundred students, so one server is enough.
The weak point is many faculty submitting at the same time, and sending email while the user waits. A background queue would fix that.
Lucky will now explain the sequence and the state changes.

## Slide 8. Sequence and state diagram (Lucky)

On the left is our main scenario step by step.
Faculty submits attendance. The system first checks that this faculty really teaches the class. If not, it stops with an error and saves nothing.
If attendance for that date and period is already there, it goes to the edit page instead. After 48 hours it is locked.
On a normal submit, the records are saved.
Then the attendance percentage is worked out again, and the risk rules are checked.
If the status changed, a flag is saved with the reason, and the mentor gets an alert. If nothing changed, no alert is sent.
On the right is the state diagram. Each student has a status for each course.
Everyone starts at Normal.
If attendance falls to between 65 and 75 percent, the student moves to Warning.
If attendance goes below 65 percent, or a test is below 40 percent, or the student is behind in two or more courses, they move to At-Risk.
When the mentor opens a case, the status becomes Under Intervention. While the mentor is handling it, new entries do not change it.
When the case is closed, it becomes Resolved. After that the student goes back to Normal, or back to At-Risk if a rule still fires.
These limits are stored in a table, so the HOD can change them without touching the code.
Sahid will now show this working.

## Slide 9. Demo (Sahid)

(Switch to the browser. Before the talk, run `flask --app app init-db` so the data is fresh.)

I am logged in as Dr. Sharma, who teaches CS501.
I open CS501, pick today's date and a new period, and click Take register.
Everyone starts as Present, so I only mark Diya Patel as Absent and submit.
The message says "attendance saved for 4 students, 1 newly flagged".
Diya's attendance went from 80 percent to 72.73 percent, so she is now in the Warning band.
Notice that the faculty does not see who was flagged or why. Only the count. That is on purpose, for privacy.
Now I switch to Prof. Verma, who is Diya's mentor.
His dashboard shows Diya under "Mentees needing action", with the reason.
I click Review to open her student record. It shows her open flags, attendance by course, test marks and the full history.
I open a case, "Remedial class". The status changes to Under Intervention.
Then I close the case with an outcome, and it changes to Resolved.
This is the same state flow Lucky just explained.
We have 26 automated tests and all of them pass. They cover the percentage formula, the 48 hour lock, every risk rule, the case flow and the access checks.
(If the live demo fails, talk through the two screenshots on this slide.)

## Slide 10. Jira and GitHub (Sahid)

On the left is our Jira timeline. Each stage is an epic with its owner, and the bars show when it ran across Sprint 1 and Sprint 2.
We made one epic for each stage and thirty tasks. Each task is labelled with the role that owns it, S1 to S4.
Every task sits in Sprint 1 or Sprint 2.
The board is linked to GitHub, so when a pull request has the Jira key in its title, it shows up inside that task.
On the right is our repo. It is public and uses the folders from the guidelines.
Each piece of work was done on its own branch, and every commit and pull request starts with its Jira key.
Pull requests 3, 4 and 5 were reviewed and approved by a teammate. You can see the approvals here.
(If there is time, open the live board and the repo.)
Lucky will now talk about ethics.

## Slide 11. Ethics, then close (Lucky, then Madiha)

Lucky:
The biggest risk in this system is the At-Risk label itself. It can hurt a student if the wrong people see it.
So only the student, their mentor and the HOD can see it. Faculty only sees a count.
Every flag saves which rule fired and the actual number, so it can be explained and corrected.
A flag is a reason for the mentor to talk to the student. It is never an automatic punishment.
We keep only the data we need. Parents are contacted only if the student agrees.
All the data in our repo is made up, and nothing secret is uploaded.
We are also honest that the demo has no real login. It is only for test data.
Madiha will close.

Madiha:
What is still only designed: a real login, sending email, report export for the HOD, the student's own page, and running on MySQL.
The repo and Jira links are on the slide.
Thank you. We are happy to take questions, and each of us will answer for our own part.

---

## Before the talk

- Laptop: start the app, `cd src` then `../.venv/bin/flask --app app init-db` and `../.venv/bin/flask --app app run --port 5050`
- Open these tabs: the app, the Jira timeline, the GitHub repo, and `diagrams/fig-07-sequence.png` (the sequence slide is small on screen, zoom this if asked)
- Do one full practice run with a timer
- More likely questions and short answers are in REHEARSAL.md
