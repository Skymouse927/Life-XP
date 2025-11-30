# Life XP – Use Case Model

This document describes the primary use cases for the **Life XP** health gamification web application.

---

## Use Case 1 — Register Account

**Actor:** Unregistered User  
**Goal:** Create a secure Life XP account.

### Preconditions
- User not authenticated.
- Life XP web app accessible.

### Main Flow
1. User selects **Sign Up**.
2. System displays registration form.
3. User enters email, username, password.
4. System validates inputs.
5. System creates user in DB with default XP/rank/streak.
6. System authenticates user and redirects to Dashboard.

### Inputs
- Email, username, password.

### Outputs
- New user record.
- Authenticated session.
- Initial dashboard data.

### Postconditions
- User has a valid account and is logged in.

### Exceptions
- Invalid input → show form errors  
- Email/username taken → prompt for new value  
- Server/DB error → generic failure message  

---

## Use Case 2 — Log In

**Actor:** Registered User  
**Goal:** Access saved progress.

### Preconditions
- Account exists.
- User is logged out.

### Main Flow
1. User selects **Log In**.
2. System displays login form.
3. User enters credentials.
4. System validates and authenticates.
5. System loads XP, streak, and today’s tasks.
6. System redirects to Dashboard.

### Inputs
- Username/email, password.

### Outputs
- Authenticated session.
- Restored user data.

### Postconditions
- User is logged in and viewing personalized dashboard.

### Exceptions
- Wrong credentials → error message  
- Disabled account → login blocked  
- DB error → retry message  

---

## Use Case 3 — Complete a Daily Task

**Actor:** Authenticated User  
**Goal:** Mark a task complete and gain progress.

### Preconditions
- User logged in.
- Today’s tasks exist.

### Main Flow
1. User views task list.
2. User selects a task and clicks **Complete**.
3. System validates task ownership/date and checks per-task cooldown.
4. If the task is on cooldown, system returns an informative error including `cooldown_remaining`.
5. If available, system marks task as complete, updates per-task JSON (`last_completed`, `total_completions`, `streak`, bonus flags), and awards XP (including any streak milestone bonuses).
6. UI updates XP bar, streak counter, task status, and cooldown display.

### Inputs
- Task ID.

### Outputs
- Updated task status.
- Updated XP and streak.

### Postconditions
- Task recorded as complete for today.

### Exceptions
- Already completed → block or route to repeat flow  
- Invalid task/user mismatch → deny  
- XP update failure → rollback and error  

---

## Use Case 4 — Re-do a Repeatable Task

**Actor:** Authenticated User  
**Goal:** Log repeated actions (e.g., hydration).

### Preconditions
- User logged in.
- Task is marked as repeatable.

### Main Flow
1. User views repeatable task.
2. User clicks **Add repetition**.
3. System validates task and limits.
4. System increments count or logs new completion.
5. XP awarded, UI updated.

### Notes
- Repeatable tasks are subject to per-task `cooldown` rules defined in `task_config.py`. The frontend receives `is_available` and `cooldown_remaining` per task from `/api/tasks/list` so it can disable the control or show a live timer.

### Inputs
- Task ID, repetition command.

### Outputs
- Updated repetition count.
- Updated XP.

### Postconditions
- Additional progress logged for day.

### Exceptions
- Task not repeatable → error  
- Max repetitions reached → block  
- DB error → no update  

---

## Use Case 5 — Earn XP & Rank Up

**Actor:** Authenticated User  
**Goal:** Gain XP and advance through rank tiers.

### Preconditions
- User logged in.
- XP-triggering event (task completion).

### Main Flow
1. System calculates XP for task.
2. System adds XP to user total.
3. System checks rank thresholds.
4. Rank updates if threshold crossed.
5. UI displays XP bar and rank badge.

### Inputs
- Task completion event.

### Outputs
- Updated XP and rank.

### Postconditions
- XP and rank remain consistent with lifetime progress.

### Exceptions
- Missing XP config → fallback/default  
- Race conditions → DB locking/transaction  

---

## Use Case 6 — View Dashboard

**Actor:** Authenticated User  
**Goal:** View health progress, XP, streak, and tasks.

### Preconditions
- User logged in.
- System holds task and XP history.

### Main Flow
1. User opens Dashboard.
2. System fetches XP, rank, streak, tasks, weekly stats.
3. UI renders progress bars, charts, and task list.

### Inputs
- Dashboard page request.

### Outputs
- Visualized progress data.

### Postconditions
- User sees accurate current/weekly status.

### Exceptions
- No past data → show empty-state UI  
- Fetch error → retry prompt  

---

## Use Case 7 — Track Daily Streak

**Actor:** Authenticated User  
**Goal:** Maintain a chain of consecutive days with activity.

### Preconditions
- User logged in.
- Streak data initialized.

### Main Flow
1. User completes first task of the day.
2. System checks last active date.
3. System applies rules:
	- Same-day completion: streak unchanged.
	- Next-day completion: streak increments.
	- >1 day gap: streak resets to 1.
4. If streak milestones are reached (2, 5, 10 days), system awards bonus XP and sets milestone flags to avoid double-awarding.
5. Updated streak and bonus status are returned to the UI.

### Inputs
- First task completion event of the day.

### Outputs
- Updated streak count.

### Postconditions
- Streak accurately reflects consecutive activity.

### Exceptions
- Timezone mismatch → use user-configured timezone  
- Race conditions → DB transactions  

---

## Use Case 8 — View Leaderboard

**Actor:** Authenticated User  
**Goal:** Compare progress with others.

### Preconditions
- User logged in.
- Leaderboard feature enabled.

### Main Flow
1. User opens **Leaderboard**.
2. System determines scope (global/friends).
3. System fetches users sorted by XP.
4. System sorts users primarily by `total_xp` (desc) and uses `max_streak` (desc) as a tiebreaker; API returns top users and the current user's entry when outside the top set.
5. UI displays ordered list with user highlighted, showing `total_xp`, `level`, `rank_tier`, and `max_streak`.

### Inputs
- Leaderboard request, optional filters.

### Outputs
- Ranked list with XP and rank data, and task category completions.

### Postconditions
- User understands standing relative to others.

### Exceptions
- No friends → show prompt  
- Sparse leaderboard → fallback messaging  
- DB error → display error  

---
