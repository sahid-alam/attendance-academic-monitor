# Evidence screenshots

Taken on 2 Dec 2026 from `main` (commit 1d57980). The app ran on a fresh synthetic database (`flask --app app init-db`), so every name and number here is made up.

## App demo (main scenario)

These follow the steps in `presentation/DEMO_SCRIPT.md`.

| File | What it shows |
|---|---|
| `app-01-faculty-home.png` | Acting as Dr. R. Sharma, with his sections |
| `app-02-section-before.png` | CS501 before the class: Diya is at 80% |
| `app-03-mark-attendance.png` | Taking attendance for 2 Dec, period 1, with Diya marked Absent |
| `app-04-section-after.png` | Saved, "1 newly flagged". Diya drops to 72.73%. The faculty doesnt see her status label |
| `app-05-mentor-alert.png` | Prof. P. Verma (mentor) sees two new alerts. Diya is Warning in CS501, and At-Risk because she is now below a cutoff in 2 courses |
| `app-06-case-opened.png` | The mentor opens a Remedial class case, so At-Risk moves to Under Intervention |
| `app-07-case-closed.png` | The mentor closes the case with an outcome, so it moves to Resolved and leaves the list |

## GitHub

| File | What it shows |
|---|---|
| `github-01-repo.png` | Repo home with the README |
| `github-02-commits.png` | Commit history on `main`, with the Jira keys in the commit titles |
| `github-03-pull-requests.png` | All 6 PRs merged, 0 open, with the reviews approved |
| `github-04-pr-review.png` | PR #4 with the review comments and the fixes |
| `github-05-contributors.png` | Commits per member |

Repo: https://github.com/sahid-alam/attendance-academic-monitor

## Jira

Board: https://sahidsworkspace-39968046.atlassian.net/jira/software/projects/AAM/boards/2
