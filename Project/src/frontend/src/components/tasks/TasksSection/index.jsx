import React, { useState, useEffect } from "react";
import { useAuth } from "../../../context/AuthContext";

export default function TasksSection() {
  const { user, refreshUser } = useAuth();
  const [expandedCategories, setExpandedCategories] = useState({});
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [confirmDialog, setConfirmDialog] = useState({ show: false, task: null });
  const [error, setError] = useState(null);

  const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5050';

  const CATEGORY_NAMES = {
    1: "Mental Health",
    2: "Physical Health",
    3: "Nutrition",
    4: "Productivity",
    5: "Hygiene",
    6: "Bonus"
  };

  // Fetch tasks on component mount
  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      const response = await fetch(`${API_URL}/api/tasks/list`, {
        credentials: 'include',
      });

      if (response.ok) {
        const data = await response.json();
        setTasks(data.tasks);
      } else {
        setError('Failed to load tasks');
      }
    } catch (err) {
      console.error('Error fetching tasks:', err);
      setError('Failed to load tasks');
    } finally {
      setLoading(false);
    }
  };

  const toggleCategory = (category) => {
    setExpandedCategories(prev => ({
      ...prev,
      [category]: !prev[category]
    }));
  };

  const handleTaskCheck = (task) => {
    setConfirmDialog({
      show: true,
      task: task
    });
  };

  const confirmTask = async () => {
    const task = confirmDialog.task;
    setConfirmDialog({ show: false, task: null });

    try {
      const response = await fetch(`${API_URL}/api/tasks/complete`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        credentials: 'include',
        body: JSON.stringify({ task_id: task.id }),
      });

      const data = await response.json();

      if (response.ok) {
        // Refresh tasks to get updated state
        await fetchTasks();
        // Refresh user data to update XP in profile
        await refreshUser();
        
        // Show success message (optional)
        console.log(`Task completed! +${data.xp_awarded} XP`);
      } else {
        if (response.status === 429 && data.cooldown_remaining_formatted) {
          setError(`Task is on cooldown. Try again in ${data.cooldown_remaining_formatted}`);
        } else {
          setError(data.error || 'Failed to complete task');
        }
      }
    } catch (err) {
      console.error('Error completing task:', err);
      setError('Failed to complete task');
    }
  };

  const cancelTask = () => {
    setConfirmDialog({ show: false, task: null });
  };

  // Group tasks by category
  const tasksByCategory = {};
  tasks.forEach(task => {
    const categoryName = CATEGORY_NAMES[task.category];
    if (!tasksByCategory[categoryName]) {
      tasksByCategory[categoryName] = [];
    }
    tasksByCategory[categoryName].push(task);
  });

  if (loading) {
    return (
      <div className="section">
        <h2>My Tasks</h2>
        <p>Loading tasks...</p>
      </div>
    );
  }

  return (
    <div className="section">
      <h2>My Tasks</h2>
      <p className="tasks-subtitle">Complete daily tasks to earn XP and level up</p>
      
      {error && (
        <div className="error-message">
          {error}
          <button onClick={() => setError(null)}>✕</button>
        </div>
      )}
      
      {confirmDialog.show && confirmDialog.task && (
        <div className="modal-overlay" onClick={cancelTask}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h3>Complete Task?</h3>
            <p>Are you sure you want to complete "<strong>{confirmDialog.task.description}</strong>" and earn <strong className="modal-xp">+{confirmDialog.task.xp_value} XP</strong>?</p>
            <div className="modal-buttons">
              <button onClick={confirmTask} className="modal-btn modal-btn-confirm">Yes, Complete</button>
              <button onClick={cancelTask} className="modal-btn modal-btn-cancel">Cancel</button>
            </div>
          </div>
        </div>
      )}
      
      <div className="categories-container">
        {Object.entries(tasksByCategory).map(([category, categoryTasks]) => (
          <div key={category} className="category-section">
            <button
              className={`category-header ${expandedCategories[category] ? 'expanded' : ''}`}
              onClick={() => toggleCategory(category)}
            >
              <span className="category-icon">{expandedCategories[category] ? '▼' : '▶'}</span>
              <span className="category-name">{category}</span>
              <span className="category-count">
                {categoryTasks.reduce((sum, t) => sum + (t.total_completions || 0), 0)} completions
              </span>
            </button>
            
            {expandedCategories[category] && (
              <div className="task-list">
                {categoryTasks.map(task => {
                  const isOnCooldown = task.cooldown_remaining > 0;
                  const formatCooldown = (seconds) => {
                    const hours = Math.floor(seconds / 3600);
                    const minutes = Math.floor((seconds % 3600) / 60);
                    const secs = Math.floor(seconds % 60);
                    
                    if (hours > 0) return `${hours}h ${minutes}m`;
                    if (minutes > 0) return `${minutes}m ${secs}s`;
                    return `${secs}s`;
                  };
                  
                  return (
                    <div
                      key={task.id}
                      className={`task-item ${isOnCooldown ? 'on-cooldown' : ''}`}
                    >
                      <input
                        type="checkbox"
                        checked={false}
                        onChange={() => !isOnCooldown && handleTaskCheck(task)}
                        className="task-checkbox"
                        disabled={isOnCooldown}
                      />
                      <div className="task-content">
                        <div className="task-main">
                          <span className="task-description">{task.description}</span>
                          <div className="task-inline-stats">
                            <span className="task-xp-badge">+{task.xp_value} XP</span>
                            {task.streak >= 1 && (
                              <span className="task-streak-badge">🔥 {task.streak}</span>
                            )}
                            {isOnCooldown && (
                              <span className="task-cooldown-badge">⏱️ {formatCooldown(task.cooldown_remaining)}</span>
                            )}
                          </div>
                        </div>
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
