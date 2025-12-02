import React from "react";

export default function XPProgressBar({ userStats }) {
  const progress = (userStats.xp / userStats.xpToNext) * 100;
  
  return (
    <div className="xp-progress">
      <div className="xp-bar-container">
        <div className="xp-bar" style={{ width: `${progress}%` }}></div>
      </div>
      <p className="xp-text">{userStats.xp} / {userStats.xpToNext} XP</p>
    </div>
  );
}
