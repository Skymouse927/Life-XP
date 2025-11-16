import React from "react";

export default function ConfirmTaskModal({ confirmDialog, confirmTask, cancelTask }) {
  if (!confirmDialog.show) return null;
  
  return (
    <div className="modal-overlay" onClick={cancelTask}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <h3>Complete Task?</h3>
        <p>Are you sure you want to complete "<strong>{confirmDialog.description}</strong>" and earn <strong className="modal-xp">+{confirmDialog.xp} XP</strong>?</p>
        <div className="modal-buttons">
          <button onClick={confirmTask} className="modal-btn modal-btn-confirm">Yes, Complete</button>
          <button onClick={cancelTask} className="modal-btn modal-btn-cancel">Cancel</button>
        </div>
      </div>
    </div>
  );
}
