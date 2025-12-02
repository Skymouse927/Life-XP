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
- Team-only retrospective focused on testing, quality, and documentation for final delivery.  
- Goal for Sprint 4: build a comprehensive automated test suite (unit, regression, integration) and finalize written documentation for the project.

---

## What Did We Do Well?
- Implemented unit tests for core backend logic (XP, streaks, cooldowns, leaderboard) and key frontend components (task interactions, XP bar, streak display).
- Added regression tests around major flows (task completion, XP updates, streak tracking, leaderboard updates) to ensure new changes didn’t break existing behaviour.
- Built integration tests that exercise full workflows end-to-end via API/UI, including streak updates, cooldown behaviour, and leaderboard refreshes.
- Created a clear test plan and test report describing scope, strategies, executed tests, and final coverage numbers, making evaluation and maintenance easier.
- Updated all core markdown documentation (sprint retrospectives, user stories, domain model, use cases) to match the final implementation.
- Closed out the final documentation and readability issues (user manual/README and readability pass), ensuring the codebase and docs are in a “handoff-ready” state.

---

## Why Did We Fail to Complete the Next Task?
- The remaining potential work was mostly stretch / polish (extra refactors, more screenshots, and deeper manual examples) beyond the core acceptance criteria for the project.
- Writing and stabilizing integration tests across backend and frontend took longer than expected due to environment configuration and data setup, limiting time for additional stretch polish.

---

## What Could Have Prevented That Failure?
- Starting the readability and user manual work earlier in parallel with feature development.
- Introducing integration test scaffolding in an earlier sprint so Sprint 4 could focus more on expanding coverage instead of setup.
- Timeboxing documentation polish work and explicitly scheduling a pass for naming, comments, and cleanup.

---

## How Can We Improve Our Velocity?
- Keep test utilities and fixtures well-organized so adding new unit/regression tests is fast.
- Standardize patterns for writing API and UI tests so new flows can reuse existing helpers.
- Treat documentation updates as incremental tasks within each story instead of deferring them to the end.

---

## What Can We Improve?
- Increase code comments and consistent naming in both backend and frontend to make onboarding easier for new contributors.
- Expand the user manual and README with more screenshots and concrete user scenarios.
- Integrate automated tests into a simple CI pipeline so the full suite runs on every push/merge, not just locally.

---

## Sprint 4 Completed Issues
- **Implement Unit Tests**  
	- Wrote unit tests for core backend logic: XP calculation, streak progression/reset, cooldown enforcement, and leaderboard ordering.  
	- Added unit tests for key frontend components: task completion buttons, XP bar updates, and streak display logic.  
	- Ensured the unit test suite runs cleanly with no failures and contributes toward the ≥70% coverage goal.

- **Implement Regression Tests**  
	- Created regression tests covering major features: task completion, XP updates, streak tracking, cooldown checks, and leaderboard updates.  
	- Verified previously working behaviours continue to function after new sprint changes.  
	- Integrated regression tests into the regular test workflow so they are run alongside unit tests.

- **Implement Integration Tests**  
	- Implemented integration tests simulating real user flows: completing tasks, observing XP and streak changes, hitting cooldown limits, and seeing leaderboard updates.  
	- Used API/UI-level tests to validate that backend and frontend pieces work together as expected.  
	- Integration suite runs without errors and serves as a final safety net before release.

- **Create Test Plan and Test Report**  
	- Authored a test plan documenting scope, test types (unit, regression, integration), tools, and coverage targets.  
	- Produced a test report summarizing executed tests, results, any failures found/fixed, and overall coverage percentage.  
	- Added both documents to the repository in the final deliverables folder.

- **Update Markdown Documentation Files**  
	- Updated `docs/sprint_retrospectives.md` with the final Sprint 4 reflection.  
	- Revised `docs/user_stories.md` to reflect the final set of implemented user stories.  
	- Updated `docs/domain_model.md` with the final domain model and explanation.  
	- Updated `docs/use_cases.md` with the finalized use case flows.  
	- Cleaned and standardized markdown formatting across key documentation files.

- **Improve Code Readability Across Project**  
	- Reviewed key backend and frontend files for readability and consistency.  
	- Added or refined comments explaining non-obvious logic, functions, components, and models.  
	- Removed unused imports, dead code, and stray console logs where found.  
	- Improved naming consistency for important symbols to better reflect their responsibilities.

- **Write User Manual & Build README**  
	- Updated the user manual to reflect final app behaviour and UI flows, including tasks, XP, streaks, cooldowns, and leaderboard.  
	- Added or refreshed screenshots to match the final UI.  
	- Ensured the main README describes how to set up, run, and use the app, serving as the primary entry point for new users.

---

## Team Velocity
- **7 story points** completed in Sprint 4 (testing, QA, and documentation).  
- The team shifted focus from feature implementation to quality and completeness, improving confidence in the final deliverable.


