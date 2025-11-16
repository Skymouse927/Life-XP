import React, { useState } from "react";

export default function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [isSignUp, setIsSignUp] = useState(false);
  const [activeTab, setActiveTab] = useState('tasks');
  const [username, setUsername] = useState('');

  const handleLogin = (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    const user = formData.get('username');
    setUsername(user);
    setIsLoggedIn(true);
  };

  const handleLogout = () => {
    setIsLoggedIn(false);
    setUsername('');
    setIsSignUp(false);
  };

  if (!isLoggedIn) {
    return (
      <div className="auth-container">
        <div className="auth-card">
          <h1 className="auth-title">Life XP</h1>
          <p className="auth-subtitle">Level up your life, one task at a time</p>
          
          <form onSubmit={handleLogin} className="auth-form">
            <h2>{isSignUp ? 'Sign Up' : 'Login'}</h2>
            
            <div className="form-group">
              <label htmlFor="username">Username</label>
              <input
                type="text"
                id="username"
                name="username"
                required
                placeholder="Enter your username"
              />
            </div>
            
            <div className="form-group">
              <label htmlFor="password">Password</label>
              <input
                type="password"
                id="password"
                name="password"
                required
                placeholder="Enter your password"
              />
            </div>
            
            {isSignUp && (
              <div className="form-group">
                <label htmlFor="confirmPassword">Confirm Password</label>
                <input
                  type="password"
                  id="confirmPassword"
                  name="confirmPassword"
                  required
                  placeholder="Confirm your password"
                />
              </div>
            )}
            
            <button type="submit" className="btn-primary">
              {isSignUp ? 'Sign Up' : 'Login'}
            </button>
          </form>
          
          <p className="auth-toggle">
            {isSignUp ? 'Already have an account?' : "Don't have an account?"}
            <button
              type="button"
              className="btn-link"
              onClick={() => setIsSignUp(!isSignUp)}
            >
              {isSignUp ? 'Login' : 'Sign Up'}
            </button>
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      <nav className="navbar">
        <div className="navbar-brand">
          <h1>Life XP</h1>
          <span className="navbar-user">Welcome, {username}!</span>
        </div>
        <div className="navbar-tabs">
          <button
            className={`nav-tab ${activeTab === 'tasks' ? 'active' : ''}`}
            onClick={() => setActiveTab('tasks')}
          >
            Tasks
          </button>
          <button
            className={`nav-tab ${activeTab === 'leaderboard' ? 'active' : ''}`}
            onClick={() => setActiveTab('leaderboard')}
          >
            Leaderboard
          </button>
          <button
            className={`nav-tab ${activeTab === 'profile' ? 'active' : ''}`}
            onClick={() => setActiveTab('profile')}
          >
            Profile
          </button>
        </div>
        <button className="btn-logout" onClick={handleLogout}>
          Logout
        </button>
      </nav>

      <main className="main-content">
        {activeTab === 'tasks' && <TasksSection />}
        {activeTab === 'leaderboard' && <LeaderboardSection />}
        {activeTab === 'profile' && <ProfileSection username={username} />}
      </main>
    </div>
  );
}

function TasksSection() {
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
      // Uncheck without confirmation
      setCompletedTasks(prev => ({
        ...prev,
        [taskId]: false
      }));
    } else {
      // Show confirmation dialog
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

function LeaderboardSection() {
  const leaderboard = [
    { rank: 1, username: 'TaskMaster', xp: 1250, level: 12 },
    { rank: 2, username: 'ProductivityPro', xp: 980, level: 10 },
    { rank: 3, username: 'GoalGetter', xp: 850, level: 9 },
    { rank: 4, username: 'FocusedFinn', xp: 720, level: 8 },
    { rank: 5, username: 'AchieveMore', xp: 650, level: 7 },
  ];

  return (
    <div className="section">
      <h2>Leaderboard</h2>
      <div className="leaderboard">
        {leaderboard.map(user => (
          <div key={user.rank} className="leaderboard-item">
            <div className="rank-badge rank-{user.rank}">#{user.rank}</div>
            <div className="user-info">
              <span className="user-name">{user.username}</span>
              <span className="user-level">Level {user.level}</span>
            </div>
            <div className="user-xp">{user.xp} XP</div>
          </div>
        ))}
      </div>
    </div>
  );
}

function ProfileSection({ username }) {
  const userStats = {
    level: 5,
    xp: 420,
    xpToNext: 500,
  };

  const progress = (userStats.xp / userStats.xpToNext) * 100;

  return (
    <div className="section">
      <h2>Profile</h2>
      <div className="profile-card">
        <div className="profile-header">
          <div className="profile-avatar">{username.charAt(0).toUpperCase()}</div>
          <div className="profile-info">
            <h3>{username}</h3>
            <p className="profile-level">Level {userStats.level}</p>
          </div>
        </div>

        <div className="xp-progress">
          <div className="xp-bar-container">
            <div className="xp-bar" style={{ width: `${progress}%` }}></div>
          </div>
          <p className="xp-text">{userStats.xp} / {userStats.xpToNext} XP</p>
        </div>
      </div>
    </div>
  );
}
