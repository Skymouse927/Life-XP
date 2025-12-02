# Domain Model - Life XP Application

## 1. Overview

This document describes the **domain model** for the backend of the Life XP application. It explains the core entities, their attributes and relationships, and how they are used by the authentication and task/XP systems.

Tech stack (backend):
- **Flask** for the HTTP API and session-based auth
- **MySQL** for ORM and database access
- **Pydantic** for request/response validation and serialization

The domain focuses on:
- Users and their authentication data
- Tasks and categories
- XP, levels, ranks, and category-specific progress
- Per-task completion history (timestamps and counts)

---

## 2. Core Entities

### 2.1 `User`

**Table:** `users`

Represents a single user account in the system.

**Key responsibilities:**
- Authenticate via username/password
- Track total XP and per-category XP
- Track per-task completion history (timestamp + count)
- Derive current level, rank, and XP progress

**Attributes (columns):**
- `user_id: int` – Primary key, auto-increment.
- `username: str` – Unique username.
- `hashed_password: str` – Password hash (Werkzeug).
- `created_at: datetime` – Account creation timestamp.

**Global XP tracking:**
- `total_xp: int` – Total XP accumulated across all tasks and categories.

**Category XP tracking:**
- `total_xp_cat_1: int` – Mental Health XP.
- `total_xp_cat_2: int` – Physical Health XP.
- `total_xp_cat_3: int` – Nutrition XP.
- `total_xp_cat_4: int` – Productivity XP.
- `total_xp_cat_5: int` – Hygiene XP.
- `total_xp_cat_6: int` – Bonus XP.

**Per-task state (JSON columns):**
Each task has its own JSON column storing per-user state:
- `task_1` … `task_31: JSON`
Current JSON structure stored per task (runtime shape):
- `id: int` – Task ID.
- `last_completed: str` – ISO timestamp of last completion (UTC).
- `total_completions: int` – How many times the user has completed this task.
- `streak: int` – Current consecutive-day streak for this task.
- `bonus_2_claimed: bool` – Whether the 2-day bonus was claimed.
- `bonus_5_claimed: bool` – Whether the 5-day bonus was claimed.
- `bonus_10_claimed: bool` – Whether the 10-day bonus was claimed.

> Note: The backend persists streak and bonus flags in per-task JSON and uses `flag_modified` to ensure SQLAlchemy writes updates to JSON columns. Cooldown enforcement is calculated at the API layer using `last_completed` and the `cooldown` value from `task_config.py`.

**Domain methods:**

- `set_password(password: str)`  
  Hashes and sets `hashed_password`.

- `check_password(password: str) -> bool`  
  Verifies a plain-text password against the stored hash.

- `get_task_state(task_id: int) -> dict`  
  Returns the JSON state for `task_{id}` (or `{}` if unset).

- `update_task_state(task_id: int, new_state: dict)`  
  Replaces the JSON state for `task_{id}`.

- `complete_task(task_id: int, xp_value: int, category: int) -> User`  
  Core domain operation for awarding XP:
  - Increases `total_xp` by `xp_value`.
  - Increases the appropriate `total_xp_cat_{category}`.
  - Updates the per-task JSON with:
    - `id`
    - `last_completed` (UTC ISO timestamp)
    - `total_completions` (incremented).

- `level: int (property)`  
  Derived from `total_xp` using `task_config.get_level_from_xp(total_xp)`.

- `rank_tier: int (property)`  
  Rank number **1–30**, computed via `task_config.get_rank_tier(total_xp)`.  
  In the current design, rank ≈ level, capped at 30.

- `xp_in_current_level: int (property)`  
  XP accumulated within the current level, from `task_config.get_xp_for_current_level(total_xp)`.

- `xp_to_next_level: int (property)`  
  XP still required to reach the next level, also from `get_xp_for_current_level`.

- `get_rank_progress() -> dict`  
  Returns detailed rank info using `task_config.get_xp_to_next_rank(total_xp)`:
  - `current_rank`
  - `next_rank` (or "Max")
  - `xp_to_next_rank`
  - `total_xp`

---

### 2.2 Task Definition (Config-driven)

Tasks are not stored as DB rows; they are defined centrally in `task_config.py`.

**Source:** `TASK_DEFINITIONS: dict[int, dict]`

Each task entry has:
- `id: int` – Task ID (1–31).
- `description: str` – User-facing text.
- `xp_value: int` – XP per completion.
- `category: int` – Category (1–6, see mapping below).
- `cooldown: int` – Currently informational only (in seconds, e.g. 86400 for 24 hours).
- `difficulty: str` – `"normal" | "medium" | "hard" | "easy"` (for UX/analytics only).

**Categories:**
- `1` – Mental Health  
- `2` – Physical Health  
- `3` – Nutrition  
- `4` – Productivity  
- `5` – Hygiene  
- `6` – Bonus

**Helper functions in `task_config.py`:**

- `get_task_definition(task_id: int) -> dict | None`  
  Returns the task definition from `TASK_DEFINITIONS` or `None` if invalid.

---

### 2.3.1 Streaks & Cooldowns (Implemented)

- `streak` is tracked per-task and stored in the user's JSON task state. The backend updates streaks on `complete_task` using UTC-aware timestamps and rules:
  - Same-day completions do not increment the streak.
  - A completion on the next day increments the streak.
  - Missing more than one day resets the streak to 1.

- Cooldowns are defined per-task in `TASK_DEFINITIONS` and enforced in `routes/tasks.py` via `get_cooldown_remaining`. The API returns `cooldown_remaining` and a formatted representation so the frontend can disable or mark tasks accordingly.

---

### 2.3 XP, Level, and Rank Model

The progression model is defined in `task_config.py` with helper functions used by the `User` entity.

#### 2.3.2 Level XP Curve

- `get_xp_for_level(level: int) -> int`  
  Returns the **total XP required** to *reach* a given level.

  Logic:
  - Level 1 starts at 0 XP.
  - XP requirement per level starts at **50** and increases by **10** each level.
  - Example cumulative thresholds:  
    - Level 2 → 50 XP total  
    - Level 3 → 110 XP total  
    - Level 4 → 180 XP total  
    - Level 5 → 260 XP total  
    - Level 6 → 350 XP total  
    - Level 7 → 450 XP total

- `get_level_from_xp(total_xp: int) -> int`  
  Computes the current level from total XP by walking the XP curve up to level 30.

---

### 2.3.3 Rank & Leaderboard

- `max_streak` (computed property) returns the largest active streak across all tasks (active = completed today or yesterday) and is used as a leaderboard tiebreaker.
- The leaderboard API sorts users by `total_xp` descending and uses `max_streak` as a tiebreaker to make rankings reflect both XP and consistency.

- `get_xp_for_current_level(total_xp: int) -> tuple[int, int]`  
  Returns:
  - `xp_in_current_level` – XP earned since the current level threshold.  
  - `xp_needed_for_next_level` – XP required to reach the next level from the current threshold.

#### 2.3.2 Rank Model

- **Ranks:** Integers `1`–`30`.
- **Mapping:** `rank = min(level, 30)` via `get_rank_tier(total_xp)`.
- Rank is used by the frontend to select the correct badge image (`/images/{rank}.png`).

Helpers:
- `get_rank_tier(total_xp: int) -> int`  
  Computes current rank from XP (via level).

- `get_xp_to_next_rank(total_xp: int) -> tuple[int, int | str, int]`  
  Returns `(current_rank, next_rank, xp_needed)` where `next_rank` is either an int or "Max" at cap.

---

## 3. API Layer and Use of Domain Model

### 3.1 Authentication (`routes/auth.py`)

Blueprint: `auth_bp`

#### 3.1.1 Signup - `POST /api/auth/signup`

**Input schema:** `UserCreate`
- `username: str` (3–255 chars, alphanumeric + `_`).
- `password: str` (min 6 chars).

**Flow:**
1. Validate request with Pydantic.
2. Check for existing `User` with same username.
3. Create new `User` and call `set_password`.
4. Commit to DB and auto-login by setting `session['user_id']` and `session['username']`.
5. Build `UserResponse` from the `User` and return it.

**Output:**
- `201 Created` with:
  - `message`
  - `user: UserResponse` (includes XP, level, rank, category XP breakdown).

#### 3.1.2 Login - `POST /api/auth/login`

**Input schema:** `UserLogin`
- `username: str`
- `password: str`

**Flow:**
1. Validate with Pydantic.
2. Find `User` by username.
3. Verify password via `user.check_password`.
4. Set session.
5. Return `UserResponse` with current XP/level/rank.

#### 3.1.3 Logout - `POST /api/auth/logout`

- Clears the Flask session.

#### 3.1.4 Get Current User - `GET /api/auth/me`

**Flow:**
1. Require `session['user_id']`.
2. Load `User` by `user_id`.
3. Return `UserResponse` for frontend (profile/dashboard, AuthContext).

#### 3.1.5 Get All Users - `GET /api/auth/users`

- Returns leaderboard-style data for all users, sorted by `total_xp` descending.
- Uses helper `get_user_tasks(user)` to include all `task_1..task_31` JSON states.

**Output per user:**
- `user_id`, `username`, `total_xp`, category XP, `created_at`, and `tasks` (per-task JSON).

---

### 3.2 Task & XP Routes (`routes/tasks.py`)

Blueprint: `tasks_bp`

#### 3.2.1 Complete Task - `POST /api/tasks/complete`

**Input schema:** `TaskCompleteRequest`
- `task_id: int` (1–31).

**Flow:**
1. Require authenticated session (`user_id` in session).
2. Validate `task_id` with Pydantic.
3. Lookup task in `TASK_DEFINITIONS`.
4. Load the current `User` from DB.
5. Call `user.complete_task(task_id, xp_value, category)`:
   - Adds XP to `total_xp` and category field.
   - Updates per-task JSON with timestamp + completion count.
6. Commit and refresh user.
7. Return:
   - `xp_awarded`
   - Task info (id, description, category)
   - Updated user XP/level/rank
   - Updated `task_state` for that task.

**Output:**
- `200 OK` with:
  - `message`
  - `xp_awarded`
  - `task`
  - `user` (XP, level, rank, level progress)
  - `task_state` (per-task JSON).

#### 3.2.2 List Tasks - `GET /api/tasks/list`

**Flow:**
1. Require authenticated session.
2. Load `User`.
3. For each `task_id` in `TASK_DEFINITIONS`:
   - Read `task_state = user.get_task_state(task_id)`.
   - Merge `TASK_DEFINITIONS[task_id]` with:
     - `total_completions`
     - `last_completed`.
4. Return `tasks` array plus a lightweight `user` object (XP, level, rank).

#### 3.2.3 My Progress - `GET /api/tasks/my-progress`

**Flow:**
1. Require authenticated session.
2. Load `User`.
3. Return detailed progress:
   - `user_id`, `username`
   - `total_xp`, `level`
   - `xp_in_current_level`, `xp_to_next_level`
   - `rank_tier`
   - `rank_progress` (from `get_rank_progress`)
   - `category_xp` mapping for all 6 categories.

---

## 4. Pydantic Schemas (`schemas/user.py`)

### 4.1 `UserCreate` & `UserLogin`
- Represent signup/login payloads.
- Enforce basic validation (length, allowed characters).

### 4.2 `UserResponse`
- Mirrors the main user-facing fields from the `User` model:
  - Identity: `user_id`, `username`, `created_at`
  - Progress: `total_xp`, `level`, `rank_tier`, `xp_in_current_level`, `xp_to_next_level`
  - Category XP: `total_xp_cat_1`…`total_xp_cat_6`

Used by `/signup`, `/login`, `/me`.

### 4.3 `TaskCompleteRequest`
- Ensures `task_id` is between 1 and 31.
- Used by `POST /api/tasks/complete`.

### 4.4 `TaskState` (conceptual)
- Original design for richer per-task state (description, xp, streak, cooldown).  
- Current persistence only uses a subset (`id`, `last_completed`, `total_completions`).

---

## 5. Conceptual Relationships

- **User → Task State (1 : 31)**  
  Each `User` has 31 JSON columns (`task_1`…`task_31`) representing their personal history per task.

- **Task Definition (Config) → User Task State**  
  `TASK_DEFINITIONS` describes static properties of tasks (XP, description, category).  
  User task JSON stores dynamic properties (completions, timestamps).

- **User → XP/Level/Rank**  
  `total_xp` drives level and rank via `task_config` functions; no separate tables.

- **User → Category XP**  
  Category XP fields provide a breakdown for analytics/visualization (e.g., which area of life the user is investing in).

---

## 6. How Frontend Uses the Domain Model

- **AuthContext (`/api/auth/me`)**
  - Reads `UserResponse` to populate global auth state with XP, level, rank, and category XP.

- **Profile / Dashboard**
  - Uses `level`, `rank_tier`, `xp_in_current_level`, `xp_to_next_level`, `total_xp` to render:
    - Level number
    - XP progress bar
    - Rank badge image based on `rank_tier`.

- **Tasks UI**
  - Uses `/api/tasks/list` to render all tasks grouped by category, with:
    - Static metadata (description, XP value, difficulty).
    - Dynamic metadata (total completions, last completed).
  - Calls `/api/tasks/complete` when a user clicks a task, then refreshes `/api/auth/me` or `/api/tasks/my-progress` to show updated XP and rank.

---

## 7. Extension Points

The current domain model is designed to be extendable:

- **Streaks & Cooldowns:**  
  The JSON per-task state and `TaskState` schema already make room for richer logic (streak counts, active cooldown). Enforcement can be added later in `User.complete_task` and `tasks_bp.complete_task`.

- **Additional Entities:**  
  If needed, tasks could be moved from config to a `tasks` table, with `user_tasks` as a join table to support arbitrary numbers of tasks.

- **Achievements/Badges:**  
  Additional tables or JSON fields could track earned achievements separate from level/rank.

- **Refined Rank Logic:**  
  Currently rank = min(level, 30). In future, rank could be a non-linear mapping of XP, time, or challenge completion.
