# Presentation script

Team AAM, Online Student Attendance & Academic Monitoring System.
11 slides, about 8 to 9 minutes. Each person talks about their own work.
Short sentences on purpose. Read them out, or say the same thing in your own words.

| Speaker | Role | Slides | Time |
|---|---|---|---|
| Madiha Iram | S4 Project Management & Documentation | 1, 3, 4, end of 11 | about 2 min |
| Lucky Dhawan | S1 Requirements & Analysis | 2, 8, 11 | about 2 min 20 s |
| Swati Agarwal | S2 Design & Database | 5, 6, 7 | about 2 min |
| Sahid Alam | S3 Development & Testing | 9, 10 | about 2 min 10 s |

---

## Who did what

This is also the table on slide 1. If ma'am asks "what did you do", say your list in your own words.

**Lucky Dhawan (S1, Requirements & Analysis)**
- Problem statement and scope
- Stakeholders
- Requirement survey
- SRS document
- Use case diagram
- Sequence diagram, including what happens when something goes wrong
- Student status state diagram
- Ethics issues and how we handle them

**Swati Agarwal (S2, Design & Database)**
- Architecture diagram
- ER diagram and database tables
- DFD Level 0, Level 1 and Level 2
- Data dictionary

**Sahid Alam (S3, Development & Testing)**
- GitHub repo and README
- Jira board setup
- Attendance part (take attendance, edit it, 48 hour lock, change log)
- Marks part
- Risk rules (the limits are read from a table, not written in the code)
- Web pages: dashboard, class page, register, marks entry, mentees list, student record
- 26 automated tests

**Madiha Iram (S4, Project Management & Documentation)**
- Process model and why we picked Scrum
- WBS, Gantt chart and risk list
- Professional responsibility statement
- Final report
- Slides
- Deployment document

---

## Slide 1. Title and team (Madiha)

Good morning ma'am. We are team AAM.
Our project is an Online Student Attendance and Academic Monitoring System.
I am Madiha. I handled project management and documentation.
This table shows who did what.
Lucky did the requirements.
Swati did the design and the database.
Sahid built and tested the working prototype.
Each of us will present our own part. Lucky will start.

## Slide 2. The problem (Lucky)

Today, attendance and marks are kept in different places.
Nobody looks at them together.
So when a student starts falling behind, it is noticed only at the end of the semester.
By then it is too late for the mentor to help.
Our system keeps attendance and marks in one place and warns the mentor early.
We have five users.
Faculty enters attendance and marks.
The mentor talks to the student and follows up.
The HOD looks after the department and sets the limits.
The student sees their own record.
The admin sets everything up.
We left out biometrics, machine learning, fees and a mobile app.
The box on the right is our main example. We use this same example in every diagram and in the demo.
Over to Madiha.

## Slide 3. Process model (Madiha)

We used Agile Scrum with two short sprints.
Sprint 1 was 19 to 22 November. We did the requirements, the design and the plan.
Sprint 2 was 23 to 26 November. We built it, tested it and wrote the report.
At the end of each sprint we reviewed what we had.
At first we planned the Incremental model.
On 19 November we saw that we did not have enough time for it, so we moved to Scrum.
Scrum let us check the design before coding, and we could see problems early.
We did not pick Waterfall. If we found a design mistake while coding, there would be no time left to go back and fix it.

## Slide 4. Plan, schedule and risks (Madiha)

We split the work into 23 small pieces across the seven stages.
Each piece has an owner, a due date, and what it waits on.
The Gantt chart shows the schedule from 19 to 27 November, with six milestones.
The critical path is the chain of work that decides the finish date. For us it goes SRS, then design, then build and testing, then the report.
Our risk list has twelve risks. We scored each one by how likely it is and how much damage it would do. These four scored highest.
Two of them really happened. Some documents were late, and the marks and risk part came one day late.
We did not change the dates on the board to look on time. We kept the real ones.
Now Swati will explain the design.

## Slide 5. DFD Level 0 and Level 1 (Swati)

On the left is Level 0. The whole system is one circle, and the users are outside it.
Faculty sends attendance and marks in, and gets a class summary back.
The mentor gets risk alerts, and sends back notes on what they did.
The HOD sets the limits and gets reports.
On the right is Level 1. Here the system is split into six processes and seven data stores.
Attendance and marks go into process 4.0.
Process 4.0 checks the risk using the rules saved in D5, and saves the flags in D6.
Then process 5.0 sends the alerts and handles the mentor's cases.
Everything that goes in and out here is the same as in Level 0. That is what "balanced" means.
Process 4.0 is the most important one for our example, so we opened it up in Level 2.

## Slide 6. DFD Level 2 (Swati)

Here process 4.0 is split into four small steps.
4.1 gets the attendance percentage and the marks.
4.2 applies the risk rules.
4.3 compares the result with the current status and updates the flag.
4.4 sends an alert, but only if the status really changed.
The table at the bottom shows that the inputs and outputs still match process 4.0 in Level 1.
Our data dictionary explains every data flow and every store. For example, it gives the attendance formula. Late counts as present.

## Slide 7. Architecture (Swati)

Our system has three layers.
The top layer is the web pages. Flask makes them on the server, and Bootstrap styles them.
The middle layer has small parts for attendance, marks, risk and alerts.
The bottom layer is the database.
The diagram shows MySQL, which is what we would use for real. For the demo we use SQLite, with the same tables, so it runs on one laptop.
We picked Flask because it is small and our team already knew Python and SQL.
One department has a few hundred students, so one server is enough.
It could get slow if many faculty submit at the same time, or if it sends emails while the user waits. A background queue would fix that.
Lucky will now explain the sequence and state diagrams.

## Slide 8. Sequence and state diagram (Lucky)

On the left is our main example, step by step.
Faculty submits attendance.
First the system checks that this faculty really teaches the class. If not, it stops with an error and saves nothing.
If attendance for that date and period is already there, it opens the edit page instead. After 48 hours it cannot be edited.
Otherwise, the attendance is saved.
Then the attendance percentage is worked out again, and the risk rules are checked.
If the student's status changed, a flag is saved with the reason, and the mentor gets an alert.
If nothing changed, no alert is sent.
On the right is the state diagram. Each student has a status in each course.
Everyone starts as Normal.
If attendance drops to between 65 and 75 percent, it becomes Warning.
If attendance goes below 65 percent, or a test score is below 40 percent, or the student is behind in two or more courses, it becomes At-Risk.
When the mentor opens a case, it becomes Under Intervention. While the mentor works on it, new marks or attendance do not change it.
When the mentor closes the case, it becomes Resolved. After that it goes back to Normal, or back to At-Risk if a rule still applies.
These limits are saved in a table, so the HOD can change them without changing the code.
Sahid will now show this working.

## Slide 9. Demo (Sahid)

(Switch to the browser. Before the talk, run `flask --app app init-db` so the data is fresh.)

I am Dr. Sharma, and I teach CS501.
I open CS501, pick today's date and a new period, and click Take register.
Everyone starts as Present. I only mark Diya Patel as Absent, and submit.
The message says "attendance saved for 4 students, 1 newly flagged".
Diya's attendance went from 80 percent to 72.73 percent. So she is now in Warning.
The faculty does not see who was flagged or why, only the count. We did that on purpose, for privacy.
Now I switch to Prof. Verma. He is Diya's mentor.
His dashboard shows Diya under "Mentees needing action", with the reason.
I click Review to open Diya's record. It shows her flags, her attendance in each course, her test marks and the full history.
I open a case and pick "Remedial class". The status changes to Under Intervention.
Then I close the case and write what changed. The status becomes Resolved.
This is the same flow Lucky just showed in the state diagram.
We wrote 26 automated tests and all of them pass. They test the percentage formula, the 48 hour lock, every risk rule, the case flow and who is allowed to see what.
(If the live demo fails, talk through the two screenshots on this slide.)

## Slide 10. Jira and GitHub (Sahid)

On the left is our Jira timeline.
Each bar is one stage of the project, with the person who owned it.
You can see when each stage ran, across Sprint 1 and Sprint 2.
Under the seven stages there are thirty tasks. Each task has a label, S1 to S4, for the person who owns it.
Jira is linked to GitHub. When a pull request has the Jira key in its title, it shows up inside that task.
On the right is our GitHub repo. It is public and uses the folders from the guidelines.
Each piece of work was done on its own branch. Every commit and pull request starts with its Jira key.
Pull requests 3, 4 and 5 were reviewed and approved by a teammate. You can see the approvals here.
(If there is time, open the live Jira timeline and the repo.)
Lucky will now talk about ethics.

## Slide 11. Ethics, then close (Lucky, then Madiha)

Lucky:
The biggest risk in our system is the At-Risk label itself. It can hurt a student if the wrong people see it.
So only the student, their mentor and the HOD can see it. Faculty only sees a count.
Every flag saves which rule fired and the real number, so it can be explained and corrected.
A flag is a reason for the mentor to talk to the student. It is never a punishment.
We only keep the data we need. Parents are contacted only if the student agrees.
All the data in our repo is made up. Nothing secret is uploaded.
We are also honest that the demo has no real login. It uses test data only.
Madiha will close.

Madiha:
Some parts are designed but not built yet: a real login, sending emails, report export for the HOD, the student's own page, and running on MySQL.
The repo and Jira links are on the slide.
Thank you ma'am. We are happy to take questions, and each of us will answer for our own part.

---

## Before the talk

- Laptop: start the app. `cd src`, then `../.venv/bin/flask --app app init-db`, then `../.venv/bin/flask --app app run --port 5050`
- Open these tabs: the app, the Jira timeline, the GitHub repo, and `diagrams/fig-07-sequence.png` (slide 8 is small on screen, so zoom into this if asked)
- Do one full practice run with a timer
- More likely questions with short answers are in REHEARSAL.md
