import React from "react";

export default function ProfileCard({ username, userStats }) {
  return (
    <div className="profile-card">
      <div className="profile-header">
        <div className="profile-avatar">{username.charAt(0).toUpperCase()}</div>
        <div className="profile-info">
          <h3>{username}</h3>
          <p className="profile-level">Level {userStats.level}</p>
        </div>
      </div>
    </div>
  );
}
