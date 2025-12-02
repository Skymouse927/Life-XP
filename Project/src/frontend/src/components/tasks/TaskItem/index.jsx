import React, { useState, useEffect, useRef } from "react";

/**
 * TaskItem Component
 * 
 * Displays a single task with:
 * - Checkbox for completion
 * - Task description and XP value
 * - Streak indicator (fire emoji with count)
 * - Live countdown timer for cooldown period
 * 
 * COOLDOWN TIMER LOGIC:
 * The component manages a local countdown that ticks down every second.
 * This provides real-time feedback without constantly polling the backend.
 * 
 * The timer only resets when the backend sends NEW cooldown data (after task completion).
 * This prevents the timer from resetting on every re-render or prop update.
 * 
 * @param {Object} task - Task object with id, description, xp_value, cooldown_remaining, streak, etc.
 * @param {Object} completedTasks - Map of task IDs to completion status
 * @param {Function} handleTaskCheck - Callback when checkbox is clicked
 * @param {Function} formatCooldown - Formats seconds into "Xh Ym" or "Xm Ys" format
 */
export default function TaskItem({ task, completedTasks, handleTaskCheck, formatCooldown }) {
  // === STATE MANAGEMENT ===
  // Local countdown state - decrements every second independently of backend
  const [localCooldown, setLocalCooldown] = useState(task.cooldown_remaining || 0);
  
  // Ref to store the interval ID for cleanup
  const intervalRef = useRef(null);
  
  // Ref to track when backend cooldown actually changes (task was completed)
  // Format: "taskId-cooldownValue" - only changes when backend sends new data
  const taskKeyRef = useRef(`${task.id}-${task.cooldown_remaining}`);

  // === SYNC WITH BACKEND COOLDOWN ===
  // Only reset countdown when the backend sends NEW cooldown data (task was completed)
  useEffect(() => {
    const newKey = `${task.id}-${task.cooldown_remaining}`;
    
    // Only update if the backend cooldown value actually changed
    // This prevents resetting the timer on every re-render
    if (newKey !== taskKeyRef.current) {
      taskKeyRef.current = newKey;
      setLocalCooldown(task.cooldown_remaining || 0);
    }
  }, [task.id, task.cooldown_remaining]);

  // === COUNTDOWN TIMER ===
  // Start/manage countdown timer that decrements every second
  useEffect(() => {
    // Clear any existing interval to prevent multiple timers
    if (intervalRef.current) {
      clearInterval(intervalRef.current);
    }

    // Only start countdown if there's time remaining
    if (localCooldown > 0) {
      // Create interval that decrements cooldown every second
      intervalRef.current = setInterval(() => {
        setLocalCooldown((prev) => {
          const newValue = prev - 1;
          // Stop the timer when it reaches 0
          if (newValue <= 0) {
            clearInterval(intervalRef.current);
            return 0;
          }
          return newValue;
        });
      }, 1000); // Run every 1000ms (1 second)
    }

    // Cleanup: Clear interval when component unmounts or cooldown changes
    return () => {
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    };
  }, [localCooldown > 0]); // Re-run when cooldown transitions between 0 and >0

  // Task is on cooldown if there's any time remaining
  const isOnCooldown = localCooldown > 0;

  return (
    <div
      className={`task-item ${completedTasks[task.id] ? 'completed' : ''} ${isOnCooldown ? 'on-cooldown' : ''}`}
    >
      {/* Checkbox - disabled when on cooldown */}
      <input
        type="checkbox"
        checked={completedTasks[task.id] || false}
        onChange={() => handleTaskCheck(task.id, task.description, task.xp_value)}
        className="task-checkbox"
        disabled={isOnCooldown}  // Prevent clicking during cooldown
      />
      <div className="task-content">
        <div className="task-main">
          <span className="task-description">{task.description}</span>
          <div className="task-inline-stats">
            {/* XP Badge - shows base XP + streak bonus */}
            <span className="task-xp-badge">
              +{task.total_xp_value || task.xp_value} XP
              {task.streak_bonus > 0 && (
                <span className="streak-bonus-indicator"> (+{task.streak_bonus})</span>
              )}
            </span>
            {/* Streak Badge - shows fire emoji and streak count */}
            {task.streak > 0 && (
              <span className="task-streak-badge">🔥 {task.streak}</span>
            )}
          </div>
        </div>
      </div>
      {/* Cooldown Timer Display - only shown when task is on cooldown */}
      {isOnCooldown && (
        <div className="task-cooldown">
          {formatCooldown(localCooldown)}
        </div>
      )}
    </div>
  );
}
