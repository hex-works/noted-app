# Sprint 3 check-in: Wed Dec 2, 2026

**Attendees:** Daniel Abalusi, Varuzhan Shahidzadeh, Yalei Xu (Aaron), Beijia Gu (Jae)
**Length:** about 30 minutes
**Sprint 3:** Nov 17 – Dec 15. Goal: Noted is online for the four of us, works on a phone, and you can search your library.

## Agenda

### 1. Where we are (5 min)

- Live site: https://noted-app-we9l.onrender.com (Render + Neon, deploys on every merge to `main`)
- Done: `NTT-121` Postgres support, `NTT-122` production settings, `NTT-123` hosting, `NTT-127` note-selection fix, US-11 library search (`NTT-14`), `NTT-126` README for hex-works (PR #6)
- 2 weeks left. The sprint ends Mon Dec 15.

### 2. Open tasks, one at a time (15 min)

For each one: what's left, any blocker, and whether it will make its due date.

| Task | Owner | Status | Due |
|---|---|---|---|
| `NTT-124` Database setup on deploy | Daniel | In Review | Tue Dec 1 (past due) |
| `NTT-128` Test for the empty-piece staff | Daniel | In Review | Tue Dec 1 (past due) |
| `NTT-129` Small cleanups | Aaron | In Progress | Tue Dec 8 |
| `NTT-125` Phone layout | Aaron | To Do | Tue Dec 8 |
| `NTT-130` Sprint 3 retro | Varuzhan | To Do | Mon Dec 15 |

- `NTT-124`: the Neon tables and demo account already exist on the live site. Does the PR only need the README steps now?
- Daniel's two PRs: who reviews them, and when?
- `NTT-125` is the "works on a phone" part of the sprint goal and hasn't started. Is Dec 8 still realistic? Does Aaron want help or a pair?

### 3. Live site check (5 min)

- Has everyone logged in to the live site?
- Try it on a phone together: create a piece, add notes, search the library. List anything that breaks or is hard to tap. That list feeds `NTT-125`.

### 4. Reviews and process (3 min)

- Open PRs a few days before the due date so there's time for review and the tests.
- Click **Update branch** when a PR is behind `main`, then wait for `pytest` to pass before merging.

### 5. Wrap-up (2 min)

- Set the retro date (on or right before Mon Dec 15). Retro answers will be collected from each person independently, as in Sprint 2.
- Confirm the action items below.

## Notes

-

## Decisions

-

## Action items

| Who | What | By |
|---|---|---|
| | | |
