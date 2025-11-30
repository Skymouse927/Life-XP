import React, { useState, useEffect, useRef } from "react";

export default function TaskItem({ task, completedTasks, handleTaskCheck, formatCooldown }) {
  const [localCooldown, setLocalCooldown] = useState(task.cooldown_remaining || 0);
  const intervalRef = useRef(null);
  const taskKeyRef = useRef(`${task.id}-${task.cooldown_remaining}`);

  // Only reset countdown when the backend sends NEW cooldown data (task was completed)
  useEffect(() => {
    const newKey = `${task.id}-${task.cooldown_remaining}`;
    
    // Only update if the backend cooldown value actually changed
    if (newKey !== taskKeyRef.current) {
      taskKeyRef.current = newKey;
      setLocalCooldown(task.cooldown_remaining || 0);
    }
  }, [task.id, task.cooldown_remaining]);

  // Start/manage countdown timer
  useEffect(() => {
    // Clear any existing interval
    if (intervalRef.current) {
      clearInterval(intervalRef.current);
    }

    // Only start countdown if there's time remaining
    if (localCooldown > 0) {
      intervalRef.current = setInterval(() => {
        setLocalCooldown((prev) => {
          const newValue = prev - 1;
          if (newValue <= 0) {
            clearInterval(intervalRef.current);
            return 0;
          }
          return newValue;
        });
      }, 1000);
    }

    // Cleanup on unmount
    return () => {
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    };
  }, [localCooldown > 0]);

  const isOnCooldown = localCooldown > 0;

  return (
    <div
      className={`task-item ${completedTasks[task.id] ? 'completed' : ''} ${isOnCooldown ? 'on-cooldown' : ''}`}
    >
      <input
        type="checkbox"
        checked={completedTasks[task.id] || false}
        onChange={() => handleTaskCheck(task.id, task.description, task.xp_value)}
        className="task-checkbox"
        disabled={isOnCooldown}
      />
      <div className="task-content">
        <div className="task-main">
          <span className="task-description">{task.description}</span>
          <div className="task-inline-stats">
            <span className="task-xp-badge">
              +{task.total_xp_value || task.xp_value} XP
              {task.streak_bonus > 0 && (
                <span className="streak-bonus-indicator"> (+{task.streak_bonus})</span>
              )}
            </span>
            {task.streak > 0 && (
              <span className="task-streak-badge">🔥 {task.streak}</span>
            )}
          </div>
        </div>
      </div>
      {isOnCooldown && (
        <div className="task-cooldown">
          {formatCooldown(localCooldown)}
        </div>
      )}
    </div>
  );
}
