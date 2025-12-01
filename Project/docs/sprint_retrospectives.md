# **Sprint 1 Retrospective (Nov 11, 2025)**

---

### Retrospective Context
- Team-only discussion, no stakeholders present.
- Focused on initial setup, architecture decisions, and aligning on process.

---

## What Did We Do Well?
- Successfully set up the full development environment (frontend, backend, and database).  
- Completed core authentication features — user registration, login, and session handling.  
- Established a consistent Git workflow with branching, pull requests, and code reviews.  
- Team communication was smooth; daily standups kept everyone aligned.  
- Finalized the project charter and scope, ensuring clarity on long-term goals.  

---

## Why Did We Fail to Complete the Next Task?
- Some technical tasks (e.g., initial database tuning and deployment config) took longer than anticipated.  
- Time was spent learning and integrating new tools (Flask, Vite, remote MySQL) which reduced capacity for stretch goals.  
- User-facing XP features were intentionally pushed to Sprint 2 to avoid rushing the foundation.  

---

## What Could Have Prevented That Failure?
- Breaking large technical setup tasks into smaller, clearly-scoped subtasks with clearer owners.  
- Earlier spike/experimentation work to de-risk environment setup before Sprint 1 officially started.  
- More conservative planning for a “first” sprint, with fewer stretch goals.  

---

## How Can We Improve Our Velocity?
- Create smaller, more atomic issues that can be completed independently.  
- Timebox investigation work so it doesn’t swallow development time.  
- Reuse templates and patterns (for routes, models, and components) instead of reinventing each time.  

---

## What Can We Improve?
- Improve time estimation — several tasks took longer than expected due to new dependencies.
- Better prioritize stories to focus on delivering user-facing value earlier.  
- Split up sprint issues into smaller, more manageable tasks with milestones.  
- Increase code documentation and add more inline comments for maintainability.  
- Implement automated testing for key routes and models to avoid regressions.  
- Schedule mid-sprint check-ins to identify blockers earlier.  

---

## Team Velocity
- **3 story points** completed in Sprint 1 (foundational setup).  
- Velocity expected to increase in later sprints as the tech stack stabilizes and reusable patterns emerge.  

---

# **Sprint 2 Retrospective (Nov 18, 2025)**

---

### Retrospective Context
- Team-only retrospective, no stakeholders present.  
- Focused on implementing the XP system, rank visuals, and connecting frontend to the live backend.

---

## What Did We Do Well?
- Implemented XP assignment on task completion, updating user XP and rank in real time.  
- Displayed XP, level, and rank on the dashboard/profile using live backend data.  
- Hooked up the task buttons so completing a task updates the database with XP value and timestamp.  
- Successfully configured and connected the MySQL database, with tables auto-creating on init.  
- Ensured XP and rank values persist correctly across logout/login cycles.  
- Added a visual rank badge system using PNG images to make progression feel rewarding.  

---

## Why Did We Fail to Complete the Next Task?
- Some polishing tasks (e.g., advanced test coverage, additional UX improvements) were not fully completed.  
- We underestimated the complexity of designing a progression curve (XP per level, 30 ranks, visual feedback).  
- Time was spent refactoring after early design choices (e.g., removing streak/cooldown logic) which reduced capacity for additional stories.

---

## What Could Have Prevented That Failure?
- Defining the XP progression model and rank system earlier, before implementing endpoints and UI.  
- Creating a clearer separation between “must-have” and “nice-to-have” acceptance criteria for each story.  
- Allocating explicit time for refactoring and cleanup in the sprint plan.  

---

## How Can We Improve Our Velocity?
- Reuse the existing XP and task APIs when adding new features, instead of creating parallel flows.  
- Continue to break stories into backend, frontend, and testing sub-tasks so work can happen in parallel.  
- Add more automated tests around XP calculation and rank logic to catch issues earlier and reduce manual verification time.  
- Separate issues into smaller tasks so more group members can work simultaneously.

---

## What Can We Improve?
- Tighten the contract between frontend and backend (clear response shapes for user, tasks, and XP).  
- Improve documentation for the XP system so future changes are easier and less risky.  
- Reduce scope creep mid-sprint by parking “cool ideas” into a backlog instead of changing active stories.  
- Continue refining UX for the dashboard to make XP progress and rank transitions even clearer.
- Make sure to complete critical tasks that must be completed before other reliant tasks can be completed earlier in the week.

---

## Sprint 2 Completed Issues
- **Display XP and Rank on Dashboard**  
	- XP bar reflects real-time XP from backend.  
	- Rank badge displays current rank correctly.  
	- Progress updates dynamically when tasks are completed.  
	- Component works with live database values.  

- **Implement XP Assignment on Task Completion**  
	- XP increases in the database immediately upon task completion.  
	- Rank tiers update based on XP thresholds / level progression.  
	- XP and rank persist after logout/login.  
	- Backend logic tested to ensure correct calculation.  

- **Update Task Completion in Database**  
	- Clicking a task button sends a request to the backend and updates the database.  
	- XP value for the task is recorded for the user.  
	- Timestamp of completion is stored (for history / future streak features).  

- **Setup Database Structure**  
	- Flask connects successfully to MySQL.  
	- Core tables (users, tasks, user-task XP) are created automatically on init.  

---

## Team Velocity
- **4 story points** completed in Sprint 2 (feature-focused work).  
- Velocity increased compared to Sprint 1 as the foundation was already in place and the team worked more in parallel across frontend and backend.

---

# **Sprint 3 Retrospective (Nov 25, 2025)**

---

### Retrospective Context
- Team-only retrospective focused on streaks, cooldowns, and leaderboard enhancements.
- Goal was to make the app more engaging and fair by introducing daily streaks and cooldown mechanics tied into the leaderboard.

---

## What Did We Do Well?
- Implemented robust backend streak logic that correctly tracks per-task streaks across days using UTC-aware timestamps.
- Fixed persistence issues so streak and cooldown data reliably save and reload from the database.
- Successfully integrated streaks into the leaderboard as a tiebreaker, making rankings more competitive and meaningful.
- Updated the frontend to display streaks and cooldowns clearly (fire and timer badges), improving user feedback and engagement.
- Added automated tests for streak progression, cooldown enforcement, and leaderboard ordering, increasing confidence in changes.

---

## Why Did We Fail to Complete the Next Task?
- Debugging time zone edge cases and SQLAlchemy JSON persistence took longer than expected, leaving less time for polish features.

---

## What Could Have Prevented That Failure?
- Anticipating JSON persistence quirks (e.g., needing `flag_modified`) earlier with a small spike/prototype.
- Clearly separating “must-have” streak and cooldown behaviours from “nice-to-have” UX enhancements in the sprint plan.
- Allocating explicit capacity for time-zone and date-boundary testing.

---

## How Can We Improve Our Velocity?
- Continue to lean on automated tests to quickly validate time-dependent logic (streaks, cooldowns) instead of relying on manual testing.
- Assign issues beforehand so more members can work simultaneously.

---

## What Can We Improve?
- Provide better in-app explanations of streak and cooldown rules so users understand why they can or cannot complete a task.
- Refine the leaderboard UI to highlight key stats (XP, streaks) more prominently and make ranking changes more visible.
- Update cooldown logic to display the live countdown timer

---

## Sprint 3 Completed Issues
- **Implemented Leaderboard Feature**
  - Iterate over all users to update the leaderboard dynamically based on total XP. Store leaderboard positions in the database for frontend display.  
  - Backend calculates total XP and streaks for all users
  - Leaderboard data updates in the database correctly
  - Frontend can fetch updated leaderboard values via API
  - Users are correctly ranked by XP, with ties broken by streaks
  - Frontend updates this order.
- **Correctly Implement Streaks Feature (Backend)**  
	- Added backend logic to track `last_completed` and `streak` per task.  
	- Implemented rules for incrementing, resetting, and maintaining streaks based on consecutive days.  
	- Ensured streaks handle edge cases like midnight boundaries and missed days using UTC-aware datetimes.  
	- Stored updated streak values in the database and fixed JSON persistence issues.  
	- Added automated tests for increment, reset, same-day behaviour, and time-zone correctness.

- **Update Streaks Feature on Frontend**  
	- Updated task UI to display streak values consistently for all tasks using backend data.  
	- Ensured expired streaks correctly display as 0, while active streaks show their current value.  
	- Surfaced each user’s `max_streak` on the leaderboard with a clear visual indicator.

- **Implement Task Cooldown**  
	- Implemented per-task cooldown logic in the backend using timestamps and cooldown durations from `task_config`.  
	- Prevented repeated XP farming by blocking completions during cooldown and returning clear error messages.  
	- Exposed cooldown status and remaining time via API so the frontend can disable or mark tasks appropriately.  
	- Added tests to verify cooldown calculation, enforcement, and expiration.

- **Update Leaderboard with XP and Streaks / Implement Daily Streak Into Leaderboard**  
	- Updated leaderboard ranking to sort users by total XP, with `max_streak` as the tiebreaker.  
	- Calculated `max_streak` per user based on active streaks (completed today or yesterday).  
	- Ensured the frontend fetches and displays updated leaderboard data, including XP, rank tier, and max streak for each player.  
	- Verified that ranking updates dynamically as users gain XP or extend/break streaks.


---

## Team Velocity
- **5 story points** completed in Sprint 3 (streaks, cooldowns, leaderboard integration).  
- Velocity increased while tackling more complex, time-dependent features, supported by stronger automated testing. This is primarily due to the due date of the project nearing.

---

# **Sprint 4 Retrospective (Dec 2, 2025)**

---

### Retrospective Context
- Team-only retrospective focused on polishing streaks, cooldowns, and leaderboard integration after initial implementations.  
- Goal for Sprint 4: surface streaks on the frontend, ensure backend streak and cooldown logic is correct and robust, and reflect daily streaks on the leaderboard.

---

## What Did We Do Well?
- Updated the frontend task UI to consistently display streak values and cooldown state, including availability flags so users get immediate feedback.
- Correctly implemented and hardened backend streak logic (UTC-aware timestamps, daily boundary handling) so streaks increment/reset as intended.
- Implemented per-task cooldown enforcement using durations from `task_config.py` and exposed remaining cooldown to the API for frontend display.
- Integrated streak information into the leaderboard: users are ordered by total XP and ties are resolved using `max_streak`, and the API returns the current user’s position when outside the top 10.
- Added unit tests and API checks for cooldown calculation, streak increment/reset behaviour, and leaderboard ordering to reduce regressions.

---

## Why Did We Fail to Complete the Next Task?
- Polishing and edge-case debugging (time zones, ISO timestamp parsing, JSON persistence semantics) consumed more time than planned.
- Frontend UX polish (live countdowns, explanatory text) remained lower priority while stabilizing backend behaviour.

---

## What Could Have Prevented That Failure?
- Running a short spike earlier to validate JSON field persistence (e.g., `flag_modified`) and timezone handling would have reduced debugging time.
- Clearer acceptance criteria separating “behavioural correctness” (must-have) from “UX polish” (nice-to-have) would make scheduling easier.
- Adding a small set of targeted date-boundary tests earlier could have caught timezone/date edge cases faster.

---

## How Can We Improve Our Velocity?
- Continue writing focused, time-dependent unit tests (streaks/cooldowns) so changes are verifiable automatically.
- Split each story into backend, frontend, and test subtasks to allow parallel work and reduce handoffs.
- Reserve a short “stability” window mid-sprint for integration and edge-case debugging.

---

## What Can We Improve?
- Provide clearer API docs for task responses: include `streak`, `last_completed`, `cooldown_remaining`, and `is_available` so frontends can depend on a stable contract.
- Add in-app microcopy explaining streak rules (when streaks increment vs break) and why a task may be on cooldown.
- Add a live countdown or disabled state on the frontend for tasks on cooldown to reduce confusion.
- Maintain a small spike checklist for date/time/JSON persistence issues when adding time-based features.

---

## Sprint 4 Completed Issues
- **Update Streaks Feature on Frontend**  
	- Task list shows current streak for each task, `is_available` state, and cooldown remaining where applicable.  
	- Visual indicators added (streak badge / timer) to make the state obvious to users.

- **Correctly Implement Streaks Feature (Backend)**  
	- Streaks stored per-task in user JSON fields and updated using UTC-aware ISO timestamps.  
	- Rules enforced: same-day completions do not increment; next-day increments streak; >1 day gap resets to 1.  
	- Bonus XP awarded at milestones (2, 5, 10 days) and flags persisted so bonuses are not double-awarded.  
	- JSON persistence handled via `flag_modified` to ensure SQLAlchemy writes JSON column updates reliably.

- **Implement Task Cooldown**  
	- Cooldown durations taken from `task_config.py`; backend calculates remaining cooldown via `get_cooldown_remaining`.  
	- Backend returns `cooldown_remaining` (seconds) and a formatted string; returns `429` with a clear message if a task is attempted on cooldown.  
	- Frontend consumes cooldown info and disables or marks tasks until cooldown expires.

- **Update Leaderboard with XP and Streaks / Implement Daily Streak onto Leaderboard**  
	- Leaderboard sorts users by `total_xp` and uses `max_streak` as a tiebreaker; top 10 returned and the current user included if outside top 10.  
	- `max_streak` is calculated by checking active streaks (completed today or yesterday) across tasks.  
	- Leaderboard entries now include `total_xp`, `level`, `rank_tier`, and `max_streak` for transparency.

---

## Team Velocity
- **5 story points** completed in Sprint 4 (streaks, cooldowns, frontend updates, leaderboard polishing).  
- Progress improved thanks to clearer domain logic and targeted tests; remaining UX polish is small but visible.


