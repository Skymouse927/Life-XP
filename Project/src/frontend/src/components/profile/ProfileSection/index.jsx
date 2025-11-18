import React from "react";

export default function ProfileSection({ username, user }) {
  // Use real user data from backend
  const userStats = {
    level: user?.level || 1,
    xp: user?.xp_in_current_level || 0,
    xpToNext: user?.xp_to_next_level || 50,
    totalXp: user?.total_xp || 0,
    rank: user?.rank_tier || 1,
  };

  const progress = (userStats.xp / userStats.xpToNext) * 100;

  return (
    <div className="section">
      <h2>Profile</h2>
      <div className="profile-card">
        <div className="profile-header">
          <img 
            src={`/images/${userStats.rank}.png`} 
            alt={`Rank ${userStats.rank}`}
            className="profile-rank-badge"
            data-rank={userStats.rank}
          />
          <div className="profile-info">
            <h3>{username}</h3>
            <p className="profile-level">Level {userStats.level} • Rank {userStats.rank}</p>
            <p className="profile-total-xp">{userStats.totalXp} Total XP</p>
          </div>
        </div>

        <div className="xp-progress">
          <div className="xp-bar-container">
            <div className="xp-bar" style={{ width: `${progress}%` }}></div>
          </div>
          <p className="xp-text">{userStats.xp} / {userStats.xpToNext} XP to next level</p>
        </div>
      </div>
    </div>
  );
}
