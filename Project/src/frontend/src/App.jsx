import React, { useState } from "react";
import AuthForm from "./components/auth";
import Navbar from "./components/navigation/Navbar";
import TasksSection from "./components/tasks";
import LeaderboardSection from "./components/leaderboard";
import ProfileSection from "./components/profile";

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
      <AuthForm 
        isSignUp={isSignUp} 
        setIsSignUp={setIsSignUp} 
        handleLogin={handleLogin} 
      />
    );
  }

  return (
    <div className="app">
      <Navbar 
        username={username}
        activeTab={activeTab}
        setActiveTab={setActiveTab}
        handleLogout={handleLogout}
      />

      <main className="main-content">
        {activeTab === 'tasks' && <TasksSection />}
        {activeTab === 'leaderboard' && <LeaderboardSection />}
        {activeTab === 'profile' && <ProfileSection username={username} />}
      </main>
    </div>
  );
}
