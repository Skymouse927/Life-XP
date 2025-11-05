# **Project Charter — Real-World Reward System (“Life XP”)**

## **Stakeholders & Roles**
- Aaron Xu - *Product Owner* 
- Abbas Merchant - *Developer*
- Abdullah Rajput - *Project Facilitator*
- Nirvan Rabbani - *Backend Developer*
- Sam Mallick - *UI/UX Designer*
- Paul A.S. Ward -  *Stakeholder/Sponsor*

---

## **Scope**
The project aims to develop a **web-based personal health and productivity app** that gamifies everyday wellness habits through an XP-based reward system.  
The app motivates users to stay consistent in mental health, physical health, nutrition, productivity, and hygiene activities by turning real-world tasks into game-like challenges with experience points (XP), streak bonuses, and leveling ranks.

---

## **Objective**
- Develop a functioning **web app (React)** integrated with a **Flask backend** and **MySQL database**.  
- Allow users to complete predefined and custom health tasks to gain XP and track streaks.  
- Implement a **leveling system** (e.g., Bronze → Silver → Gold → Platinum → Diamond) to visualize progress.  
- Maintain **good Git documentation**, version control, and test coverage using **Pytest**.  
- Deliver a fully functional demo and project documentation within a **4-week development period**.

---

## **Deliverables**
- `src/` directory containing full Flask + React source code.  
- `docs/` folder with:
  - `user_stories.md`, `domain_model.md`, `use_cases.md`
  - `test_plan.md` and `test_report.md` (Pytest coverage ≥70%)  
  - `user_manual.md` (installation + usage guide)  
  - `review_presentation.pdf` and `demo.mp4` (final demo)  
  - `sprint_retrospectives.md` (agile reflections)  
- Versioned GitLab repository with clean commit history and tagged `v1.0` release.  
- Functional API endpoints for tasks, users, XP tracking, and streak progression.  
- Responsive React UI that connects to Flask via RESTful API.

---

## **Success Criteria**
- App runs end-to-end on local setup with Flask backend + MySQL database.  
- Users can:
  - View, add, and complete tasks in various health categories.  
  - Gain XP and streak bonuses upon task completion.  
  - Level up through visual ranking tiers.  
- All features documented and tested (>70% coverage via Pytest).  
- Clean, readable GitLab repository with consistent Scrum progress and retrospectives.  
- Demo video showcases all core user stories functioning correctly.

---

## **Risks**

| Type | Description | Mitigation |
|------|--------------|-------------|
| **Technical** | Integration issues between React frontend and Flask backend | Early setup of communication via REST API |
| **Time** | 4-week time span limits feature depth | Prioritize core MVP (XP + tasks + streaks) before UI polish |
| **Team Coordination** | Uneven workload or unclear roles | Weekly Scrum meetings and updated GitLab issues |
| **Database** | MySQL connection/configuration problems | Shared `.env` config |
| **Testing** | Low coverage or test flakiness | Incremental Pytest setup per module from week 2 onward |

---

## **Constraints**
- **Time:** 4 weeks total (4 sprints)  
- **Budget:** $0 (open-source tools only)  
- **Tools:** Flask, MySQL, Pytest, React (permitted stack)  
- **Team:** 5 members with shared development responsibilities  
