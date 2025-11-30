# **Simple Guide — Life XP**

This short guide helps you use Life XP to track healthy habits, earn points, build streaks, and compare progress on the leaderboard. It is written for end users — no technical details.

---

## Quick Start

- Create an account and log in.
- Open **Tasks** to see actions you can complete.
- Use **Leaderboard** to see how you compare with others.
 - Use **Leaderboard** to see how you compare with others.

<img src="images/login.png" alt="Login screen" width="800" />
---

## Doing Tasks

- Tap the checkbox or button on a Task to mark it complete.
- When a Task is completed you earn points (XP) and the app updates your progress immediately.
- If a Task is temporarily unavailable, the app will show how long until you can complete it again.
 - If a Task is temporarily unavailable, the app will show how long until you can complete it again.

<img src="images/Tasks.png" alt="Tasks page" width="800" />
---

## Points & Level

- Points (XP) measure your progress — the more tasks you complete, the more XP you earn.
- Your level rises as you gain XP; your profile displays current level and progress toward the next level.
 - Your level rises as you gain XP; your profile displays current level and progress toward the next level.

<img src="images/profile.png" alt="Profile progress" width="800" />
---

## Streaks — keep the momentum

- A streak counts how many days in a row you've completed a specific Task.
- Keep doing a Task on consecutive days to grow the streak and earn small bonus points at milestones.
- If you miss days, the streak will reset for that Task.

---

## Leaderboard — friendly competition

- The leaderboard ranks users by total points so you can see how you compare.
- Consistent streaks also help when users have similar points.
 - Consistent streaks also help when users have similar points.

<img src="images/leaderboard.png" alt="Leaderboard" width="800" />
---

## Troubleshooting (quick)

- No points after completing a Task? Check whether the Task was available or on temporary cooldown — the UI shows this.
- Streak not increasing? Make sure you completed the Task on consecutive days.
- Still stuck? Note your username and approximate times, then contact the support or project team.

---

## Need More Help

If you want more detail or a walkthrough, tell me what to add (e.g., screenshots, tips for building streaks, or a printable quick-reference).

*End of simple guide.*

# **User Manual — Life XP**

This manual explains how Life XP works from a user's perspective and how to use the app to track healthy habits, earn XP, grow streaks, and compare progress on the leaderboard. It assumes you interact with the web UI which communicates with the backend to persist progress.

---

## Quick Start

- **Create account:** Open the app and sign up with a `username` and `password`.
- **Log in:** Sign in to restore your progress and open the dashboard.
- **Main sections:** Use the top navigation to switch between **Tasks**, **Leaderboard**, and **Profile**.

---

## Tasks — What you can do

- **See your tasks:** The Tasks page lists available tasks grouped by category (Mental Health, Physical Health, Nutrition, Productivity, Hygiene, Bonus).
- **Complete a task:** Click the task checkbox/button to mark it done. When successful, you immediately receive the XP for that task and the UI updates to show your new XP and any streak changes.
- **Availability & cooldowns:** Some tasks have cooldowns (e.g., once per day). If a task is on cooldown the app will show it as unavailable and display a remaining time. Attempting to complete a task on cooldown will fail and show a message explaining how long until it becomes available.
- **Repeatable tasks:** A few tasks can be repeated in a day but still respect cooldown limits; the UI indicates availability.

UI indicators to watch:
- XP badge: — how much XP you'll get for completing the task.
- Streak badge: `🔥` — current consecutive-day streak for that specific task.
- Cooldown/availability — a countdown or disabled control when a task is not currently available.

---

## XP, Levels, and Rank — what they mean

- **XP (Experience Points):** Completing tasks grants XP. XP accumulates to your `total_xp` and determines progression.
- **Levels:** Your total XP maps to a Level (progressive thresholds). The dashboard shows how far you are through the current level and how much XP is needed for the next level.
- **Rank badge:** A visual badge (rank tier) represents your level-based rank on the profile and leaderboard.
- **Category XP:** XP is also tracked per category (e.g., Nutrition), visible in profile/progress screens.

---

## Streaks — consistency rewarded

- **What a streak is:** A per-task consecutive-day count that grows when you complete the same task on consecutive days.
- **How streaks change:**
  - Completing the same task multiple times on the same UTC calendar day does not increment the streak.
  - Completing the task on the next UTC day increments the streak by 1.
  - Missing more than one day resets the streak to 1 on the next completion.
- **Streak bonuses:** When you reach streak milestones, you receive bonus XP (current milestones: 2 days → +50 XP, 5 days → +100 XP, 10 days → +500 XP). Bonuses are recorded so they are not awarded repeatedly for the same milestone.

Where you’ll see streaks:
- On each task, the `🔥` badge shows the task’s current streak.
- Profile/leaderboard shows a user's `max_streak` (highest active streak across all tasks).

---

## Leaderboard — compare your progress

- **Sorting rules:** The leaderboard ranks users by `total_xp` (highest first). If users are tied by XP, `max_streak` is used as the tiebreaker so consistency matters.
- **What is shown:** For each user the leaderboard shows position, username, level/rank badge, total XP, and max streak.
- **Top list / your entry:** The leaderboard returns the top users (top 10) and includes your own entry even if you are outside the top list so you can see your place.

---

## Profile & Progress

- **Profile:** Shows your username, level, rank badge, total XP, and category XP breakdown.
- **Progress bar:** Visualizes XP progress in the current level and how much is needed for the next level.
- **Task history:** The backend stores `last_completed` and `total_completions` per task; this data is used to show recent activity and evaluate streaks/cooldowns.

---

## Common Questions (FAQ)

- Q: "Why didn't my streak increase?"  
  A: Streaks are calculated using UTC calendar days. Completing the same task more than once in the same UTC day will not increase the streak; you must complete it on the following UTC day for an increment. Also, missing more than one day resets the streak.
- Q: "Why didn't I get XP when I clicked?"  
  A: The task may be on cooldown. The UI shows a cooldown timer; wait until it expires or check the message explaining `cooldown_remaining`.
- Q: "How do milestone bonuses work?"  
  A: When a task streak reaches certain thresholds (2/5/10), the system awards an extra XP bonus once and marks that milestone as claimed for that task; the flag resets only if the streak breaks.
- Q: "Is my data saved?"  
  A: Yes — accounts, XP, streaks, and per-task history are saved in the backend database and persist across sessions.

---

## Best Practices & Tips

- Use UTC-aware daily habits: since streaks use UTC boundaries, try to complete tasks consistently within the same UTC day window.
- Check the Tasks page before attempting repeat completions — the UI shows availability and cooldowns.
- Use the leaderboard as motivation; `max_streak` matters when XP ties occur.






