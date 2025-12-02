import React from "react";
import TaskItem from "../TaskItem";

export default function TaskCategory({ category, tasks, expandedCategories, completedTasks, toggleCategory, handleTaskCheck, formatCooldown }) {
  return (
    <div className="category-section">
      <button
        className={`category-header ${expandedCategories[category] ? 'expanded' : ''}`}
        onClick={() => toggleCategory(category)}
      >
        <span className="category-icon">{expandedCategories[category] ? '▼' : '▶'}</span>
        <span className="category-name">{category}</span>
        <span className="category-count">
          {tasks.filter(t => completedTasks[t.id]).length}/{tasks.length}
        </span>
      </button>
      
      {expandedCategories[category] && (
        <div className="task-list">
          {tasks.map(task => (
            <TaskItem
              key={task.id}
              task={task}
              completedTasks={completedTasks}
              handleTaskCheck={handleTaskCheck}
              formatCooldown={formatCooldown}
            />
          ))}
        </div>
      )}
    </div>
  );
}
