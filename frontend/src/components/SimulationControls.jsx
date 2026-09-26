import {
  startSimulation,
  stopSimulation,
  resetSimulation,
  stepSimulation,
} from "../services/api"

function SimulationControls({ data, onUpdate }) {
  const running = data?.running ?? false

  const handleStart = async () => {
    try {
      await startSimulation()

      if (onUpdate) {
        await onUpdate()
      }
    } catch (error) {
      console.error("Start simulation error:", error)
      alert(`Unable to start simulation: ${error.message}`)
    }
  }

  const handleStop = async () => {
    try {
      await stopSimulation()

      if (onUpdate) {
        await onUpdate()
      }
    } catch (error) {
      console.error("Stop simulation error:", error)
      alert(`Unable to stop simulation: ${error.message}`)
    }
  }

  const handleReset = async () => {
    try {
      await resetSimulation()

      if (onUpdate) {
        await onUpdate()
      }
    } catch (error) {
      console.error("Reset simulation error:", error)
      alert(`Unable to reset simulation: ${error.message}`)
    }
  }

  const handleStep = async () => {
    try {
      await stepSimulation()

      if (onUpdate) {
        await onUpdate()
      }
    } catch (error) {
      console.error("Step simulation error:", error)
      alert(`Unable to step simulation: ${error.message}`)
    }
  }

  return (
    <div className="dashboard-card simulation-controls">
      <h2>Simulation Controls</h2>

      <div className="control-buttons">

        <button
          onClick={handleStart}
          disabled={running}
        >
          ▶️ Start
        </button>

        <button
          onClick={handleStop}
          disabled={!running}
        >
          ⏹️ Stop
        </button>

        <button
          onClick={handleStep}
        >
          ⏭️ Step
        </button>

        <button
          onClick={handleReset}
        >
          ↻ Reset
        </button>

      </div>

      <div className="simulation-info">
        <p>
          Status:{" "}
          <strong>
            {data?.status ?? "stopped"}
          </strong>
        </p>

        <p>
          Simulation Step:{" "}
          <strong>
            {data?.step ?? 0}
          </strong>
        </p>

        <p>
          Simulation Time:{" "}
          <strong>
            {data?.time ?? 0}s
          </strong>
        </p>
      </div>
    </div>
  )
}

export default SimulationControls