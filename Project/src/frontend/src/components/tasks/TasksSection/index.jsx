import React, { useState, useEffect } from "react";
import TaskItem from "../TaskItem";
// import ConfirmationModal from "../ConfirmationModal";

export default function TasksSection({ activeTab }) {
  const [tasks, setTasks] = useState([]);
  const [completedTasks, setCompletedTasks] = useState({});
  const [expandedCategories, setExpandedCategories] = useState({});
  const [showModal, setShowModal] = useState(false);
  const [selectedTask, setSelectedTask] = useState(null);

  const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5050';

  const CATEGORY_NAMES = {
    1: "Mental Health",
    2: "Physical Health",
    3: "Nutrition",
    4: "Productivity",
    5: "Hygiene",
    6: "Bonus"
  };

  // Fetch tasks on component mount and when tab becomes active
  useEffect(() => {
    fetchTasks();
  }, []);

  useEffect(() => {
    if (activeTab === 'tasks') {
      fetchTasks();
    }
  }, [activeTab]);

  const fetchTasks = async () => {
    try {
      const response = await fetch(`${API_URL}/api/tasks/list`, {
        credentials: 'include',
      });
      const data = await response.json();
      setTasks(data.tasks || []);
    } catch (error) {
      console.error("Error fetching tasks:", error);
    }
  };

  const handleTaskCheck = (taskId, description, xp) => {
    setSelectedTask({ id: taskId, description, xp });
    setShowModal(true);
  };

  const confirmTaskCompletion = async () => {
    try {
      const response = await fetch(`${API_URL}/api/tasks/complete`, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ task_id: selectedTask.id }),
      });

      if (response.ok) {
        setCompletedTasks({ ...completedTasks, [selectedTask.id]: true });
        
        // Re-fetch all tasks to get updated cooldowns and streaks
        await fetchTasks();
        
        // Clear completion animation after 2 seconds
        setTimeout(() => {
          setCompletedTasks((prev) => ({ ...prev, [selectedTask.id]: false }));
        }, 2000);
      } else {
        const errorData = await response.json();
        alert(errorData.error || "Failed to complete task");
      }
    } catch (error) {
      console.error("Error completing task:", error);
      alert("Failed to complete task");
    } finally {
      setShowModal(false);
      setSelectedTask(null);
    }
  };

  const toggleCategory = (categoryId) => {
    setExpandedCategories((prev) => ({
      ...prev,
      [categoryId]: !prev[categoryId],
    }));
  };

  const formatCooldown = (seconds) => {
    if (seconds <= 0) return "Available";
    
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = Math.floor(seconds % 60);

    if (hours > 0) {
      return `${hours}h ${minutes}m`;
    } else if (minutes > 0) {
      return `${minutes}m ${secs}s`;
    } else {
      return `${secs}s`;
    }
  };

  const categories = {
    1: { name: "Mental Health" },
    2: { name: "Physical Health" },
    3: { name: "Nutrition" },
    4: { name: "Productivity" },
    5: { name: "Hygiene" },
    6: { name: "Bonus" },
  };

  return (
    <div className="section">
      <h2>Tasks</h2>
      <p className="tasks-subtitle">Complete tasks to earn XP and level up!</p>

      <div className="categories-container">
        {Object.entries(categories).map(([categoryId, categoryInfo]) => {
          const categoryTasks = tasks.filter((t) => t.category === parseInt(categoryId));
          const isExpanded = expandedCategories[categoryId];

          return (
            <div key={categoryId} className="category-section">
              <button
                className={`category-header ${isExpanded ? "expanded" : ""}`}
                onClick={() => toggleCategory(categoryId)}
              >
                <span className="category-icon">{isExpanded ? "▼" : "▶"}</span>
                <span className="category-name">{categoryInfo.name}</span>
                <span className="category-count">{categoryTasks.length} tasks</span>
              </button>

              {isExpanded && (
                <div className="task-list">
                  {categoryTasks.map((task) => (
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
        })}
      </div>

      {/* Temporarily disable modal until we create the component */}
      {showModal && selectedTask && (
        <div className="modal-overlay" onClick={() => {
          setShowModal(false);
          setSelectedTask(null);
        }}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h3>Complete Task?</h3>
            <p>{selectedTask.description}</p>
            <p className="modal-xp">+{selectedTask.xp} XP</p>
            <div className="modal-buttons">
              <button 
                className="modal-btn modal-btn-cancel"
                onClick={() => {
                  setShowModal(false);
                  setSelectedTask(null);
                }}
              >
                Cancel
              </button>
              <button 
                className="modal-btn modal-btn-confirm"
                onClick={confirmTaskCompletion}
              >
                Complete
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
