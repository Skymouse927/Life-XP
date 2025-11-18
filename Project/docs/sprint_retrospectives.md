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

