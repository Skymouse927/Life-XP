import React from "react";

export default function ProfileSection({ username, user }) {
  // Use real user data if available, otherwise fallback to mock data
  const userStats = {
    level: user?.level || 5,
    xp: user?.total_xp || 420,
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
