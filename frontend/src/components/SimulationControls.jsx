import {
  startSimulation,
  stopSimulation,
} from "../services/api";

function SimulationControls({
  running,
}) {
  async function handleStart() {
    try {
      await startSimulation();
    } catch (error) {
      console.error(error);
    }
  }

  async function handleStop() {
    try {
      await stopSimulation();
    } catch (error) {
      console.error(error);
    }
  }

  return (
    <div className="simulation-controls">

      <button
        className="start-button"
        onClick={handleStart}
        disabled={running}
      >
        ▶ Start Simulation
      </button>

      <button
        className="stop-button"
        onClick={handleStop}
        disabled={!running}
      >
        ■ Stop
      </button>

    </div>
  );
}

export default SimulationControls;