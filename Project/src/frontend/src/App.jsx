import React from "react";

export default function App() {
  // No functionality—just a placeholder view.
  return (
    <div className="container">
      <h1>Life XP</h1>
      <p>React shell is running. Connect to Flask at <code>{import.meta.env.VITE_API_URL}</code>.</p>
      <p>(No app logic implemented yet.)</p>
    </div>
  );
}
