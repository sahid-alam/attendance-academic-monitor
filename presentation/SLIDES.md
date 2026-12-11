# Slides and speaker notes

Generated from `slides.json` by `build_deck.py`. Edit the JSON, not this file.

Total planned time: 8 min 40 s across 11 slides.

## 1. Online Student Attendance & Academic Monitoring System

Speaker: Madiha Iram, S4 Project Management & Documentation. About 25 seconds.

Good morning ma'am. We are team AAM. Our project is an Online Student Attendance and Academic Monitoring System. I am Madiha, I handled project management and documentation. The table shows what each of us did. Lucky did requirements and analysis, Swati did the design and the database, and Sahid built and tested the prototype. Each of us presents our own part. Lucky will start with the problem.

## 2. Students who fall behind are found too late

Speaker: Lucky Dhawan, S1 Requirements & Analysis. About 45 seconds.

The problem is simple. Attendance and marks are kept in different places and nobody looks at them together. So a student who is slipping is found at the end of the semester, when its too late for a mentor to help. We have five users. Faculty records attendance and marks, mentors follow up, the HOD sees the department and sets thresholds, students see their own record, and the admin sets things up. We kept biometrics, ML, fees and a mobile app out of scope. On the right is the one scenario we follow through every model and the demo. Over to Madiha for the process.

## 3. Agile Scrum in two short sprints

Speaker: Madiha Iram, S4 Project Management & Documentation. About 45 seconds.

We used Scrum with two four-day sprints. Sprint 1 was requirements, design and the plan. Sprint 2 was build, test and the report. Each sprint ends with a review and a retro and gives an increment. We started with an Incremental plan of five increments over six weeks, but on 19 November it was clear we did not have six weeks, so we moved to Scrum. Scrum still gives increments, but it added a review before coding and daily visibility of blockers. Waterfall was rejected because a design mistake found while coding would leave no time to fix it.

## 4. Plan: WBS, schedule and risks

Speaker: Madiha Iram, S4 Project Management & Documentation. About 40 seconds.

The WBS has 23 work packages over the seven stages. Each has an owner, a due date and what it depends on. The Gantt chart shows the baseline schedule from 19 to 27 November with six milestones. The critical path runs from the SRS through design, build, tests and the report. Our risk register has twelve risks scored by likelihood and impact. These four scored highest. Two of them did happen, the documents ran late and marks and risk landed a day after M4. We kept the original dates visible instead of changing them.

## 5. DFD Level 0 and Level 1

Speaker: Swati, S2 Design & Database. About 45 seconds.

Level 0 on the left is the context diagram. The whole system is one process and the five users are outside it. Faculty sends attendance and marks in and gets a class summary back. The mentor gets risk alerts and sends back intervention notes. The HOD sets the limits and gets reports. Level 1 on the right breaks it into six processes and seven data stores. Attendance and marks go into process 4.0, which checks the risk using the rules in D5 and saves flags in D6. Process 5.0 sends the alerts and handles the mentor cases. Every outside flow matches Level 0, that is the balancing check. Process 4.0 matters most for our scenario, so we expanded it.

## 6. DFD Level 2: process 4.0 Evaluate academic risk

Speaker: Swati, S2 Design & Database. About 40 seconds.

Here process 4.0 is broken into four steps. 4.1 fetches the attendance percentage and marks. 4.2 applies the active rules. 4.3 compares the result with the current status and updates the flag. 4.4 raises an alert to process 5.0, but only if the status actually changed. The balancing table at the bottom shows every input and output still matches 4.0 at Level 1. The data dictionary defines each flow and store, for example the attendance formula where Late counts as attended.

## 7. Architecture: three layers on Flask

Speaker: Swati, S2 Design & Database. About 35 seconds.

We used three layers. The pages are made on the server using Flask and Bootstrap, so there is no separate frontend. The Flask routes call small parts for attendance, marks, risk and notifications. The diagram shows our target setup with MySQL. For the demo we run the same tables on SQLite, so it works on one laptop. We chose Flask because it is small and our team already knew Python and SQL. One department has a few hundred students, so one server is enough. The weak point is many faculty submitting at the same time, and sending email while the user waits. A background queue would fix that. Lucky will now explain the sequence and the state changes.

## 8. Main scenario: sequence and status changes

Speaker: Lucky Dhawan, S1 Requirements & Analysis. About 60 seconds.

On the left is our main scenario as a sequence. Faculty submits attendance. The system first checks that this faculty really teaches the class. If not, it stops with an error and saves nothing. If that date and period already exist it goes to the edit page instead, and after 48 hours it is locked. On a normal submit the records are saved, the attendance percentage is worked out again and the risk rules are checked. If the status changed, a flag is saved with the reason and the mentor gets an alert. If nothing changed, no alert. On the right is the state diagram. Everyone starts at Normal. Between 65 and 75 percent the student moves to Warning. Below 65 percent, a test below 40 percent, or behind in two or more courses, they move to At-Risk. When the mentor opens a case the status becomes Under Intervention, and new entries do not change it. When the case is closed it becomes Resolved. After that the student goes back to Normal, or back to At-Risk if a rule still fires. The limits are stored in a table, so the HOD can change them without touching the code. Sahid will now show this working.

## 9. Demo: attendance in, mentor alerted, case opened

Speaker: Sahid Alam, S3 Development & Testing. About 90 seconds.

I will switch to the browser for this. I am Dr. Sharma, who teaches CS501. I open CS501, pick the date and a new period, and take the register. Everyone starts as Present, so I only mark Diya Patel absent and submit. The message says attendance saved, 1 newly flagged. Diya went from 80 percent to 72.73 percent, so she is now Warning. Faculty does not see who was flagged or why, only the count, that is on purpose for privacy. Now I switch to Prof. Verma, her mentor. His dashboard shows Diya under mentees needing action, with the reason. I click Review to open her student record, with her open flags, attendance by course, marks and the full history. I open a Remedial class case and the status changes to Under Intervention. Then I close it with an outcome and it changes to Resolved. That is the same state flow Lucky just showed. We have 26 automated tests and all of them pass, covering the percentage formula, the 48 hour lock, every risk rule, the case flow and the access checks. If the live demo fails, I talk through the two screenshots on this slide. The right one is Diya's record after the case was opened.

## 10. How we managed tasks and the repo

Speaker: Sahid Alam, S3 Development & Testing. About 40 seconds.

On the left is our Jira timeline. Each stage is an epic with its owner, and the bars show when it ran across Sprint 1 and Sprint 2. Under the epics are thirty tasks. Each task is labelled with the role that owns it, S1 to S4, and sits in Sprint 1 or Sprint 2. The board is linked to GitHub, so a pull request with the Jira key in its title shows up inside that task. On the right is the repo. It is public and uses the folders from the guidelines. Each piece of work was on its own branch, and every commit and pull request starts with its Jira key. Pull requests 3, 4 and 5 were reviewed and approved by a teammate before merging. If there is time I will open the live board and the repo. Lucky will now talk about ethics.

## 11. Ethics: a flag starts a conversation, not a penalty

Speaker: Lucky Dhawan (S1), then Madiha Iram (S4). About 55 seconds.

Lucky: The biggest risk in this system is the At-Risk label itself. It can hurt a student if the wrong people see it. So only the student, their mentor and the HOD can see it, and faculty only sees a count. Every flag saves which rule fired and the actual number, so it can be explained and corrected. A flag is a reason for the mentor to talk to the student, never an automatic punishment. We keep only the data we need, and parents are contacted only if the student agrees. All the data in our repo is made up, and the demo has no real login. Madiha will close.

Madiha: What is still only designed is a real login, sending email, report export for the HOD, the student's own page, and running on MySQL. The repo and Jira links are on the slide. Thank you. We are happy to take questions, and each of us will answer for our own part.
