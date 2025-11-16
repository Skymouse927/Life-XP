import React from "react";

export default function LeaderboardSection() {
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
