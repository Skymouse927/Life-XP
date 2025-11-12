import React from "react";

export default function LeaderboardItem({ user }) {
  return (
    <div className="leaderboard-item">
      <div className={`rank-badge rank-${user.rank}`}>#{user.rank}</div>
      <div className="user-info">
        <span className="user-name">{user.username}</span>
        <span className="user-level">Level {user.level}</span>
      </div>
      <div className="user-xp">{user.xp} XP</div>
    </div>
  );
}
