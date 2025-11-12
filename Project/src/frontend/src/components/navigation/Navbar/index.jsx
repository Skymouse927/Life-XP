import React from "react";

export default function Navbar({ username, activeTab, setActiveTab, handleLogout }) {
  return (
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
  );
}
