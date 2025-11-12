import React from "react";

export default function AuthForm({ isSignUp, setIsSignUp, handleLogin }) {
  return (
    <div className="auth-container">
      <div className="auth-card">
        <h1 className="auth-title">Life XP</h1>
        <p className="auth-subtitle">Level up your life, one task at a time</p>
        
        <form onSubmit={handleLogin} className="auth-form">
          <h2>{isSignUp ? 'Sign Up' : 'Login'}</h2>
          
          <div className="form-group">
            <label htmlFor="username">Username</label>
            <input
              type="text"
              id="username"
              name="username"
              required
              placeholder="Enter your username"
            />
          </div>
          
          <div className="form-group">
            <label htmlFor="password">Password</label>
            <input
              type="password"
              id="password"
              name="password"
              required
              placeholder="Enter your password"
            />
          </div>
          
          {isSignUp && (
            <div className="form-group">
              <label htmlFor="confirmPassword">Confirm Password</label>
              <input
                type="password"
                id="confirmPassword"
                name="confirmPassword"
                required
                placeholder="Confirm your password"
              />
            </div>
          )}
          
          <button type="submit" className="btn-primary">
            {isSignUp ? 'Sign Up' : 'Login'}
          </button>
        </form>
        
        <p className="auth-toggle">
          {isSignUp ? 'Already have an account?' : "Don't have an account?"}
          <button
            type="button"
            className="btn-link"
            onClick={() => setIsSignUp(!isSignUp)}
          >
            {isSignUp ? 'Login' : 'Sign Up'}
          </button>
        </p>
      </div>
    </div>
  );
}