import React, { useState } from "react";

export default function TasksSection() {
  const [expandedCategories, setExpandedCategories] = useState({});
  const [completedTasks, setCompletedTasks] = useState({});
  const [confirmDialog, setConfirmDialog] = useState({ show: false, taskId: null, description: '', xp: 0 });

  const taskCategories = {
    'Mental Health': [
      { id: 'mh1', description: 'Call family', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'mh2', description: 'Do something you like doing for 10 minutes', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'mh3', description: 'Meditate for 5 minutes', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'mh4', description: 'Journal 3 sentences', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'mh5', description: 'Sleep 8 hours', xp: 10, difficulty: 'normal', streak: 0, cooldown: 0 },
    ],
    'Physical Health': [
      { id: 'ph1', description: '10 Pushups', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'ph2', description: '5 minute walk', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'ph3', description: 'Go to the gym', xp: 20, difficulty: 'hard', streak: 0, cooldown: 0 },
      { id: 'ph4', description: 'Go on a run', xp: 10, difficulty: 'medium', streak: 0, cooldown: 0 },
      { id: 'ph5', description: 'Play a sport', xp: 10, difficulty: 'medium', streak: 0, cooldown: 0 },
      { id: 'ph6', description: 'Stretch 5 minutes', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
    ],
    'Nutrition': [
      { id: 'n1', description: 'Eat a fruit/vegetable', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'n2', description: 'Eat breakfast', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'n3', description: 'Eat lunch', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'n4', description: 'Eat dinner', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'n5', description: 'Drink water', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'n6', description: 'No caffeine for a day', xp: 15, difficulty: 'medium', streak: 0, cooldown: 0 },
    ],
    'Productivity': [
      { id: 'p1', description: 'Max social media 60 minutes a day', xp: 20, difficulty: 'hard', streak: 0, cooldown: 0 },
      { id: 'p2', description: 'Complete an assignment', xp: 10, difficulty: 'medium', streak: 0, cooldown: 0 },
      { id: 'p3', description: 'Check emails', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'p4', description: 'Apply to job/internship', xp: 30, difficulty: 'hard', streak: 0, cooldown: 0 },
      { id: 'p5', description: 'Study/Learn for 1 hour', xp: 10, difficulty: 'medium', streak: 0, cooldown: 0 },
    ],
    'Hygiene': [
      { id: 'h1', description: 'Morning skincare', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'h2', description: 'Night skincare', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'h3', description: 'Cold shower', xp: 30, difficulty: 'hard', streak: 0, cooldown: 0 },
      { id: 'h4', description: 'Warm shower', xp: 20, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'h5', description: 'Do laundry', xp: 10, difficulty: 'easy', streak: 0, cooldown: 0 },
      { id: 'h6', description: 'Brush teeth', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'h7', description: 'Make bed', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
    ],
    'Bonus': [
      { id: 'b1', description: 'Complement somebody', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'b2', description: 'Practice language for 10 minutes', xp: 10, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'b3', description: 'Delete 10 unneeded photos', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
      { id: 'b4', description: 'Dress intentionally (no lazy outfit)', xp: 5, difficulty: 'normal', streak: 0, cooldown: 0 },
    ],
  };

  const toggleCategory = (category) => {
    setExpandedCategories(prev => ({
      ...prev,
      [category]: !prev[category]
    }));
  };

  const handleTaskCheck = (taskId, taskDescription, taskXP) => {
    if (completedTasks[taskId]) {
      setCompletedTasks(prev => ({
        ...prev,
        [taskId]: false
      }));
    } else {
      setConfirmDialog({
        show: true,
        taskId: taskId,
        description: taskDescription,
        xp: taskXP
      });
    }
  };

  const confirmTask = () => {
    setCompletedTasks(prev => ({
      ...prev,
      [confirmDialog.taskId]: true
    }));
    setConfirmDialog({ show: false, taskId: null, description: '', xp: 0 });
  };

  const cancelTask = () => {
    setConfirmDialog({ show: false, taskId: null, description: '', xp: 0 });
  };

  const formatCooldown = (hours) => {
    if (hours === 0) return 'Ready';
    return `${hours}h`;
  };

  const getDifficultyClass = (difficulty) => {
    switch(difficulty) {
      case 'hard': return 'difficulty-hard';
      case 'medium': return 'difficulty-medium';
      case 'easy': return 'difficulty-easy';
      default: return 'difficulty-normal';
    }
  };

  return (
    <div className="section">
      <h2>My Tasks</h2>
      <p className="tasks-subtitle">Complete daily tasks to earn XP and level up</p>
      
      {confirmDialog.show && (
        <div className="modal-overlay" onClick={cancelTask}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h3>Complete Task?</h3>
            <p>Are you sure you want to complete "<strong>{confirmDialog.description}</strong>" and earn <strong className="modal-xp">+{confirmDialog.xp} XP</strong>?</p>
            <div className="modal-buttons">
              <button onClick={confirmTask} className="modal-btn modal-btn-confirm">Yes, Complete</button>
              <button onClick={cancelTask} className="modal-btn modal-btn-cancel">Cancel</button>
            </div>
          </div>
        </div>
      )}
      
      <div className="categories-container">
        {Object.entries(taskCategories).map(([category, tasks]) => (
          <div key={category} className="category-section">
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
                  <div
                    key={task.id}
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
                ))}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
