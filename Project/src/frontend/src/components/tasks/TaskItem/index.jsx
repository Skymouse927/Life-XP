import React from "react";

export default function TaskItem({ task, completedTasks, handleTaskCheck, formatCooldown }) {
  return (
    <div
      className={`task-item ${completedTasks[task.id] ? 'completed' : ''}`}
    >
      <input
        type="checkbox"
        checked={completedTasks[task.id] || false}
        onChange={() => handleTaskCheck(task.id, task.description, task.xp)}
        className="task-checkbox"
      />
      <div className="task-content">
        <div className="task-main">
          <span className="task-description">{task.description}</span>
          <div className="task-inline-stats">
            <span className="task-xp-badge">+{task.xp} XP</span>
            <span className="task-streak-badge">🔥 {task.streak}</span>
          </div>
        </div>
      </div>
      <div className="task-cooldown">
        {formatCooldown(task.cooldown)}
      </div>
    </div>
  );
}
