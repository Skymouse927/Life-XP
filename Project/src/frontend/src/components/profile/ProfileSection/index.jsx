import React, { useState, useEffect } from "react";

export default function ProfileSection({ username, user }) {
  const [tasks, setTasks] = useState([]);
  const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5050';

  // Fetch tasks on component mount
  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      const response = await fetch(`${API_URL}/api/tasks/list`, {
        credentials: 'include',
      });

      if (response.ok) {
        const data = await response.json();
        setTasks(data.tasks);
      }
    } catch (err) {
      console.error('Error fetching tasks:', err);
    }
  };

  // Use real user data from backend
  const userStats = {
    level: user?.level || 1,
    xp: user?.xp_in_current_level || 0,
    xpToNext: user?.xp_to_next_level || 50,
    totalXp: user?.total_xp || 0,
    rank: user?.rank_tier || 1,
  };

  const progress = (userStats.xp / userStats.xpToNext) * 100;

  // Category names mapping
  const CATEGORY_NAMES = {
    1: "Mental Health",
    2: "Physical Health",
    3: "Nutrition",
    4: "Productivity",
    5: "Hygiene",
    6: "Bonus"
  };

  // Get XP per category
  const categoryXP = {
    1: user?.total_xp_cat_1 || 0,
    2: user?.total_xp_cat_2 || 0,
    3: user?.total_xp_cat_3 || 0,
    4: user?.total_xp_cat_4 || 0,
    5: user?.total_xp_cat_5 || 0,
    6: user?.total_xp_cat_6 || 0,
  };

  // Calculate total completions per category from tasks (same logic as TasksSection)
  const calculateCategoryCompletions = () => {
    const completions = { 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0 };
    
    tasks.forEach(task => {
      const category = task.category;
      const totalCompletions = task.total_completions || 0;
      
      if (category && completions[category] !== undefined) {
        completions[category] += totalCompletions;
      }
    });
    
    return completions;
  };

  // Calculate current streak and longest streak from tasks
  const calculateStreaks = () => {
    let currentStreak = 0;
    let longestStreak = 0;
    
    tasks.forEach(task => {
      const taskStreak = task.streak || 0;
      
      // Current streak is the highest active streak
      if (taskStreak > currentStreak) {
        currentStreak = taskStreak;
      }
      
      // Longest streak tracks the maximum ever
      if (taskStreak > longestStreak) {
        longestStreak = taskStreak;
      }
    });
    
    return { currentStreak, longestStreak };
  };

  // Calculate efficiency stats
  const calculateEfficiencyStats = () => {
    // Account age in days
    const accountAge = user?.created_at 
      ? Math.max(1, Math.floor((Date.now() - new Date(user.created_at).getTime()) / (1000 * 60 * 60 * 24)))
      : 1;
    
    // Total completions
    const totalCompletions = tasks.reduce((sum, task) => sum + (task.total_completions || 0), 0);
    
    // XP per day
    const xpPerDay = (userStats.totalXp / accountAge).toFixed(1);
    
    // Tasks per day
    const tasksPerDay = (totalCompletions / accountAge).toFixed(1);
    
    // Dominant category (highest XP percentage)
    let dominantCategory = null;
    let maxXP = 0;
    Object.entries(categoryXP).forEach(([catId, xp]) => {
      if (xp > maxXP) {
        maxXP = xp;
        dominantCategory = CATEGORY_NAMES[catId];
      }
    });
    
    // Most active category (highest completion count)
    const categoryCompletions = calculateCategoryCompletions();
    let mostActiveCategory = null;
    let maxCompletions = 0;
    Object.entries(categoryCompletions).forEach(([catId, count]) => {
      if (count > maxCompletions) {
        maxCompletions = count;
        mostActiveCategory = CATEGORY_NAMES[catId];
      }
    });
    
    // XP percentages per category
    const categoryPercentages = {};
    Object.entries(categoryXP).forEach(([catId, xp]) => {
      categoryPercentages[catId] = userStats.totalXp > 0 
        ? ((xp / userStats.totalXp) * 100).toFixed(1)
        : 0;
    });
    
    return {
      accountAge,
      xpPerDay,
      tasksPerDay,
      dominantCategory: dominantCategory || "None",
      mostActiveCategory: mostActiveCategory || "None",
      categoryPercentages
    };
  };

  const categoryCompletions = calculateCategoryCompletions();
  const { currentStreak, longestStreak } = calculateStreaks();
  const efficiencyStats = calculateEfficiencyStats();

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
          
          {/* Current Streak Display */}
          <div style={{ 
            marginLeft: 'auto',
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            padding: '1rem 1.5rem',
            background: 'rgba(249, 115, 22, 0.1)',
            borderRadius: '12px',
            border: '2px solid rgba(249, 115, 22, 0.3)'
          }}>
            <div style={{ 
              fontSize: '2rem', 
              fontWeight: 700, 
              color: '#f97316',
              lineHeight: 1
            }}>
              {currentStreak > 0 ? `🔥 ${currentStreak}` : '0'}
            </div>
            <div style={{ 
              fontSize: '0.75rem', 
              color: 'var(--gray)',
              fontWeight: 600,
              marginTop: '0.25rem'
            }}>
              Current Streak
            </div>
          </div>
        </div>

        <div className="xp-progress">
          <div className="xp-bar-container">
            <div className="xp-bar" style={{ width: `${progress}%` }}></div>
          </div>
          <p className="xp-text">{userStats.xp} / {userStats.xpToNext} XP to next level</p>
        </div>

        {/* Stats Section */}
        <div style={{ marginTop: '2rem' }}>
          <h3 style={{ fontSize: '1.2rem', color: 'var(--dark-gray)', marginBottom: '1.5rem', fontWeight: 600 }}>
            Category Statistics
          </h3>
          
          {/* Combined Stats Grid - 3x2 layout */}
          <div style={{ 
            display: 'grid', 
            gridTemplateColumns: 'repeat(3, 1fr)', 
            gap: '1rem',
            marginBottom: '2rem'
          }}>
            {Object.entries(CATEGORY_NAMES).map(([catId, catName]) => (
              <div 
                key={`category-${catId}`} 
                className="stat-card"
                style={{ padding: '1.25rem' }}
              >
                <div className="stat-label" style={{ 
                  marginBottom: '0.75rem',
                  fontSize: '0.85rem',
                  color: 'var(--dark-gray)',
                  fontWeight: 600
                }}>
                  {catName}
                </div>
                
                {/* XP Display */}
                <div style={{ marginBottom: '0.5rem' }}>
                  <div style={{ 
                    fontSize: '1.5rem', 
                    fontWeight: 700, 
                    color: 'var(--primary-green)',
                    lineHeight: 1
                  }}>
                    {categoryXP[catId]}
                  </div>
                  <div style={{ 
                    fontSize: '0.7rem', 
                    color: 'var(--gray)',
                    fontWeight: 500
                  }}>
                    XP ({efficiencyStats.categoryPercentages[catId]}%)
                  </div>
                </div>
                
                {/* Completions Display */}
                <div>
                  <div style={{ 
                    fontSize: '1.25rem', 
                    fontWeight: 700, 
                    color: 'var(--dark-gray)',
                    lineHeight: 1
                  }}>
                    {categoryCompletions[catId]}
                  </div>
                  <div style={{ 
                    fontSize: '0.75rem', 
                    color: 'var(--gray)',
                    fontWeight: 500
                  }}>
                    Completions
                  </div>
                </div>
              </div>
            ))}
          </div>

          {/* Achievement & Efficiency Section */}
          <div style={{ 
            display: 'grid', 
            gridTemplateColumns: '1fr 1fr', 
            gap: '1.5rem',
            marginBottom: '2rem'
          }}>
            {/* Longest Streak */}
            <div>
              <h4 style={{ fontSize: '1rem', color: 'var(--dark-gray)', marginBottom: '1rem', fontWeight: 600 }}>
                Achievement
              </h4>
              <div className="stat-card" style={{ padding: '1.5rem', textAlign: 'center' }}>
                <div className="stat-value" style={{ color: '#f97316', fontSize: '2.5rem' }}>
                  {longestStreak > 0 ? `🔥 ${longestStreak}` : '0'}
                </div>
                <div className="stat-label" style={{ fontSize: '1rem', color: 'var(--dark-gray)', fontWeight: 600 }}>
                  Longest Streak
                </div>
              </div>
            </div>

            {/* Efficiency Stats */}
            <div>
              <h4 style={{ fontSize: '1rem', color: 'var(--dark-gray)', marginBottom: '1rem', fontWeight: 600 }}>
                Efficiency
              </h4>
              <div className="stat-card" style={{ padding: '1.25rem' }}>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: '0.85rem', color: 'var(--gray)', fontWeight: 500 }}>XP per Day</span>
                    <span style={{ fontSize: '1.1rem', fontWeight: 700, color: 'var(--primary-green)' }}>
                      {efficiencyStats.xpPerDay}
                    </span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: '0.85rem', color: 'var(--gray)', fontWeight: 500 }}>Tasks per Day</span>
                    <span style={{ fontSize: '1.1rem', fontWeight: 700, color: 'var(--primary-green)' }}>
                      {efficiencyStats.tasksPerDay}
                    </span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: '0.85rem', color: 'var(--gray)', fontWeight: 500 }}>Dominant Category</span>
                    <span style={{ fontSize: '0.9rem', fontWeight: 700, color: 'var(--dark-gray)' }}>
                      {efficiencyStats.dominantCategory}
                    </span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: '0.85rem', color: 'var(--gray)', fontWeight: 500 }}>Most Active</span>
                    <span style={{ fontSize: '0.9rem', fontWeight: 700, color: 'var(--dark-gray)' }}>
                      {efficiencyStats.mostActiveCategory}
                    </span>
                  </div>
                  <div style={{ 
                    display: 'flex', 
                    justifyContent: 'space-between', 
                    alignItems: 'center',
                    paddingTop: '0.5rem',
                    borderTop: '1px solid var(--light-gray)'
                  }}>
                    <span style={{ fontSize: '0.75rem', color: 'var(--gray)', fontWeight: 500 }}>Account Age</span>
                    <span style={{ fontSize: '0.85rem', fontWeight: 600, color: 'var(--gray)' }}>
                      {efficiencyStats.accountAge} {efficiencyStats.accountAge === 1 ? 'day' : 'days'}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
