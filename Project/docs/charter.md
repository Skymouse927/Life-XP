# **Project Charter — Real-World Reward System (“Life XP”)**

---

## **Stakeholders & Roles**

| Name | Role | Responsibility |
|------|------|----------------|
| **Aaron Xu** | Product Owner | Define vision, manage scope, and ensure alignment with project goals |
| **Abbas Merchant** | Scrum Master | Implement key features and manage frontend-backend integration |
| **Abdullah Rajput** | Project Facilitator | Coordinate meetings, maintain sprint tracking, and manage communication |
| **Nirvan Rabbani** | Backend Developer | Build Flask backend, design database schema, and handle API logic |
| **Sam Mallick** | UI/UX Designer | Create responsive and engaging frontend designs |
| **Paul A.S. Ward** | Stakeholder / Sponsor | Approve milestones, oversee project direction, and provide feedback |

---

## **Project Description**

The **Life XP** project is a **web-based personal health and productivity platform** that gamifies real-world wellness habits.  
Users earn experience points (XP), streak bonuses, and level ranks for completing healthy daily tasks related to **mental health, fitness, nutrition, hygiene, and productivity**.

The app blends elements of **habit tracking and role-playing games** to motivate users through progression systems and achievement visuals.  
Built using a **React frontend**, **Flask backend**, and **MySQL database**, the project will demonstrate full-stack functionality within a structured Agile workflow over 4 sprints (4 weeks).

Core focus areas include:
- XP, streak, and leveling systems for user motivation  
- Customizable and predefined daily tasks  
- Visual ranking tiers (Bronze → Diamond)  
- Full documentation, testing, and deployment-ready architecture  

---

## **Scope**

The **scope** of the Life XP project includes all features and system components required to deliver a cohesive and engaging wellness tracking platform.  
Each feature is interconnected through a shared XP and streak progression system managed by the Flask backend and stored in a MySQL database.

### **1. Core Features**

1. **User Authentication & Profiles**
   - Users can register, log in, and manage personal profiles.
   - Profiles store XP, streak data, and rank.
   - Authentication managed through secure Flask sessions or JWT tokens.
   - Connected directly to the `users` table in MySQL.

2. **Task Management System**
   - Users can view **predefined wellness tasks** (e.g., meditation, exercise, hydration) and **create custom tasks**.
   - Each task has a category, XP value, completion status, and timestamp.
   - CRUD operations handled through RESTful API endpoints (`/tasks`).
   - Data persisted in a `tasks` table linked to the user by `user_id`.

3. **XP & Leveling Engine**
   - Completing tasks grants XP based on task difficulty or type.
   - XP totals update dynamically in the user’s profile.
   - Thresholds define **rank tiers** (e.g., Bronze, Silver, Gold, Platinum, Diamond).
   - Flask backend handles XP accumulation and rank progression logic.

4. **Streak & Consistency Tracker**
   - Tracks daily completion of at least one task.
   - Consecutive days increase streak count and bonus XP.
   - Missed days reset streak.
   - Tightly integrated with XP engine and visible in the dashboard.

5. **Dashboard & Progress Visualization**
   - Central UI where users can view:
     - XP bar and current level
     - Active streak counter
     - Completed tasks by category
     - Rank badge and next milestone
   - React components fetch live data from Flask via API and display using visual elements like progress bars and badges.

6. **Notifications & Reminders (Stretch Feature)**
   - Optional feature for sending daily or scheduled task reminders.
   - Implemented using Flask background jobs (e.g., APScheduler).
   - Enhances user engagement and retention.

7. **Analytics & Insights (Stretch Feature)**
   - Weekly summary of completed tasks, XP gained, and streak statistics.
   - Chart components visualize user progress trends.
   - Data derived from MySQL tables and aggregated on the backend.

---

### **2. System Integration**

- **Frontend (React):**
  - Handles user interaction, input validation, and progress visualization.
  - Uses Axios or Fetch API to communicate with Flask endpoints.
  - React Router for navigation between pages (Dashboard, Tasks, Profile).

- **Backend (Flask):**
  - Manages API routes, business logic, XP calculations, and data integrity.
  - Handles authentication and session management.
  - Implements RESTful routes: `/users`, `/tasks`, `/xp`, `/streaks`.

- **Database (MySQL):**
  - Stores user credentials, task data, XP history, and streak logs.
  - Implements relationships between users and their respective tasks.

---

### **3. Out of Scope**

- Mobile application or native Android/iOS versions.  
- Third-party API integrations (e.g., fitness trackers or external databases).  
- Advanced gamification features like achievements or multiplayer interaction.

---

## **Objectives**

- Build a **React + Flask** web app integrated with a **MySQL database**  
- Enable users to **complete, track, and manage tasks** that contribute to XP and streak progress  
- Implement a **leveling system** (Bronze → Silver → Gold → Platinum → Diamond) to visualize achievements  
- Maintain **good Git documentation**, version control, and **≥70% test coverage (Pytest)**  
- Deliver a **fully functional demo** and comprehensive **project documentation** within 4 weeks  

---

## **Deliverables**

- **Source Code (`src/`):** Flask + React implementation with modular structure  
- **Documentation (`docs/`):**  
  - `user_stories.md`, `domain_model.md`, `use_cases.md`  
  - `test_plan.md`, `test_report.md` (Pytest coverage ≥70%)  
  - `user_manual.md` (installation + usage)  
  - `sprint_retrospectives.md` (Agile reflections)  
  - `review_presentation.pdf` and `demo.mp4` (final demo)  
- **GitLab Repository:**  
  Clean, versioned history with tagged `v1.0` release  
- **Functional System:**  
  RESTful API, responsive UI, and MySQL integration tested end-to-end  

---

## **Success Criteria**

- End-to-end integration of React frontend, Flask backend, and MySQL database  
- Users can:  
  - Create, view, and complete tasks  
  - Earn XP and streak bonuses  
  - Progress through visual rank tiers  
- ≥70% automated test coverage with Pytest  
- Clear documentation, organized Git repository, and consistent sprint updates  
- Final demo video effectively showcases all major user stories and features  

---

## **Assumptions**

- All team members will remain actively engaged throughout the 4 sprints  
- The project will rely solely on open-source tools (no budgeted software)  
- Development environments will remain consistent and compatible  
- Users will access the system primarily through a modern web browser  
- Scope will remain focused on MVP features to ensure timely delivery  
- Internet connectivity will be stable during collaborative and testing phases  

---

## **Risks**

| Type | Description | Impact | Mitigation |
|------|--------------|---------|-------------|
| **Technical** | Possible integration issues between Flask and React | High | Establish REST API early and perform iterative integration testing |
| **Database** | MySQL configuration or connection errors | Medium | Use a shared `.env` configuration file and local setup guide |
| **Time Constraints** | 4-week timeline may restrict scope and testing | High | Prioritize MVP (XP + tasks + streaks) before UI polish |
| **Team Coordination** | Unclear responsibilities or uneven workload | Medium | Weekly Scrum meetings and updated GitLab issue tracking |
| **Testing** | Insufficient Pytest coverage or unreliable tests | Medium | Implement incremental test development starting week 2 |
| **UI/UX Consistency** | Non-responsive or inconsistent design | Low | Adopt standardized frameworks (e.g., Tailwind) for responsiveness |
| **Deployment Issues** | Local vs. production environment mismatch | Medium | Maintain consistent dependency versions and deployment documentation |
| **Data Integrity** | XP/streak data inconsistencies during updates | Medium | Add validation checks and database transaction rollback handling |

---

## **Constraints**

- **Time:** 4 weeks (4 sprints)  
- **Budget:** $0 (open-source tools only)  
- **Team Size:** 5 members  
- **Technology Stack:** Flask (Python), MySQL, React, Pytest  
- **Deliverables Deadline:** End of Sprint 4  

---

## **Sign-Off**

| Name | Role | Signature | Date |
|------|------|------------|------|
| **Aaron Xu** | Product Owner | Aaron Xu | November 11, 2025 |
| **Abbas Merchant** | Developer | Abbas Merchant | November 11, 2025 |
| **Abdullah Rajput** | Project Facilitator | Abdullah Rajput | November 11, 2025 |
| **Nirvan Rabbani** | Backend Developer | Nirvan Rabbani | November 11, 2025 |
| **Sam Mallick** | UI/UX Designer | Sam Mallick | November 11, 2025 |
| **Paul A.S. Ward** | Stakeholder / Sponsor | ___________________ | ___________________ |

---