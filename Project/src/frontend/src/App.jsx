import React, { useState } from "react";
import { AuthProvider, useAuth } from "./context/AuthContext";
import AuthForm from "./components/auth/AuthForm";
import Navbar from "./components/navigation/Navbar";
import TasksSection from "./components/tasks/TasksSection";
import LeaderboardSection from "./components/leaderboard/LeaderboardSection";
import ProfileSection from "./components/profile/ProfileSection";

function AppContent() {
  const { user, loading, logout, error } = useAuth();
  const [activeTab, setActiveTab] = useState('tasks');

  console.log('Auth state:', { user, loading, error });

  if (loading) {
    console.log('Still loading...');
    return (
      <div className="loading-container">
        <p>Loading...</p>
      </div>
    );
  }

  if (!user) {
    console.log('No user, showing AuthForm');
    try {
      return <AuthForm />;
    } catch (err) {
      console.error('AuthForm render error:', err);
      return <div>Error loading auth form: {err.message}</div>;
    }
  }

  console.log('User logged in:', user);
  
  return (
    <div className="app">
      <Navbar 
        username={user.username}
        activeTab={activeTab}
        setActiveTab={setActiveTab}
        handleLogout={logout}
      />

      <main className="main-content">
        {activeTab === 'tasks' && <TasksSection activeTab={activeTab} />}
        {activeTab === 'leaderboard' && <LeaderboardSection />}
        {activeTab === 'profile' && <ProfileSection username={user.username} user={user} />}
      </main>
    </div>
  );
}

export default function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  );
}
