import React, { useState, useEffect } from "react";

export default function LeaderboardSection() {
  const [leaderboardData, setLeaderboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchLeaderboard();
  }, []);

  const fetchLeaderboard = async () => {
    try {
      setLoading(true);
      const response = await fetch("http://localhost:5050/api/leaderboard/", {
        method: "GET",
        credentials: "include",
        headers: {
          "Content-Type": "application/json",
        },
      });

      if (!response.ok) {
        throw new Error("Failed to fetch leaderboard");
      }

      const data = await response.json();
      setLeaderboardData(data);
      setError(null);
    } catch (err) {
      console.error("Error fetching leaderboard:", err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="section">
        <h2>Leaderboard</h2>
        <div className="loading">Loading leaderboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="section">
        <h2>Leaderboard</h2>
        <div className="error">Error: {error}</div>
      </div>
    );
  }

  if (!leaderboardData) {
    return (
      <div className="section">
        <h2>Leaderboard</h2>
        <div className="no-data">No leaderboard data available</div>
      </div>
    );
  }

  const { top_users, current_user_entry, total_users } = leaderboardData;

  return (
    <div className="section">
      <div className="leaderboard-header">
        <h2>Leaderboard</h2>
        <div className="stat-box">
          <span className="stat-icon">👥</span>
          <div className="stat-content">
            <span className="stat-number">{total_users}</span>
            <span className="stat-label">Total Players</span>
          </div>
        </div>
      </div>
      
      <div className="leaderboard">
        {top_users.map((user) => (
          <div 
            key={user.user_id} 
            className={`leaderboard-item ${user.is_current_user ? 'current-user' : ''} ${user.position <= 3 ? `rank-${user.position}` : ''}`}
          >
            <div className="rank-badge">
              {user.position === 1 && '🥇'}
              {user.position === 2 && '🥈'}
              {user.position === 3 && '🥉'}
              {user.position > 3 && `#${user.position}`}
            </div>
            <img 
              src={`/images/${user.rank_tier}.png`} 
              alt={`Rank ${user.rank_tier}`}
              className="leaderboard-rank-badge"
              data-rank={user.rank_tier}
            />
            <div className="user-info">
              <span className="user-name">
                {user.username}
                {user.is_current_user}
              </span>
              <span className="user-level">Level {user.level} • Rank {user.rank_tier}</span>
            </div>
            <div className="user-stats">
              <div className="user-xp">{user.total_xp.toLocaleString()} XP</div>
              {user.max_streak > 0 && (
                <div className="user-streak">🔥 {user.max_streak}</div>
              )}
            </div>
          </div>
        ))}

        {current_user_entry && (
          <>
            <div className="leaderboard-divider">
              <span>...</span>
            </div>
            <div className="leaderboard-item current-user your-position">
              <div className="rank-badge">#{current_user_entry.position}</div>
              <img 
                src={`/images/${current_user_entry.rank_tier}.png`} 
                alt={`Rank ${current_user_entry.rank_tier}`}
                className="leaderboard-rank-badge"
                data-rank={current_user_entry.rank_tier}
              />
              <div className="user-info">
                <span className="user-name">
                  {current_user_entry.username}
                </span>
                <span className="user-level">
                  Level {current_user_entry.level} • Rank {current_user_entry.rank_tier}
                </span>
              </div>
              <div className="user-stats">
                <div className="user-xp">{current_user_entry.total_xp.toLocaleString()} XP</div>
                {current_user_entry.max_streak > 0 && (
                  <div className="user-streak">🔥 {current_user_entry.max_streak}</div>
                )}
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
}
