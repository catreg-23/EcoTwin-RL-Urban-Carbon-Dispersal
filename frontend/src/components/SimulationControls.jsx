import React from "react";

export default function SimulationControls({
  running,
  onStart,
  onStop,
  onReset
}) {
  return (
    <div className="controls">

      <button
        className="start-button"
        onClick={onStart}
        disabled={running}
      >
        ▶️ Start PPO Simulation
      </button>

      <button
        className="stop-button"
        onClick={onStop}
        disabled={!running}
      >
        ■ Stop Simulation
      </button>

      <button
        className="reset-button"
        onClick={onReset}
      >
        ↻ Reset
      </button>

    </div>
  );
}