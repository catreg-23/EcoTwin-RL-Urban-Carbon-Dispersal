import { useEffect, useState } from "react";

import {
  getHealth,
  getSimulation,
  startSimulation,
  stopSimulation,
  resetSimulation,
  stepSimulation,
} from "../services/api";

function SimulationControls() {
  const [status, setStatus] = useState("Stopped");
  const [backend, setBackend] = useState("Checking...");
  const [error, setError] = useState("");

  async function checkBackend() {
    try {
      await getHealth();
      setBackend("Connected");
    } catch (err) {
      setBackend("Not connected");
      setError(err.message);
    }
  }

  async function handleStart() {
    try {
      setError("");

      const data = await startSimulation();

      setStatus(data.running ? "Running" : "Stopped");
      setBackend("Connected");
    } catch (err) {
      setError(`Unable to start simulation: ${err.message}`);
    }
  }

  async function handleStop() {
    try {
      setError("");

      const data = await stopSimulation();

      setStatus(data.running ? "Running" : "Stopped");
    } catch (err) {
      setError(`Unable to stop simulation: ${err.message}`);
    }
  }

  async function handleReset() {
    try {
      setError("");

      const data = await resetSimulation();

      setStatus(data.running ? "Running" : "Stopped");
      setBackend("Connected");
    } catch (err) {
      setError(`Unable to reset simulation: ${err.message}`);
    }
  }

  async function handleStep() {
    try {
      setError("");

      const data = await stepSimulation();

      setStatus(data.running ? "Running" : "Stopped");
    } catch (err) {
      setError(`Unable to step simulation: ${err.message}`);
    }
  }

  useEffect(() => {
    checkBackend();

    const timer = setInterval(async () => {
      try {
        const data = await getSimulation();

        setBackend("Connected");
        setStatus(data.running ? "Running" : "Stopped");
      } catch {
        setBackend("Not connected");
      }
    }, 2000);

    return () => clearInterval(timer);
  }, []);

  return (
    <div className="simulation-controls">
      <div className="button-row">
        <button onClick={handleStart}>Start Simulation</button>

        <button onClick={handleStop}>Stop</button>

        <button onClick={handleStep}>Step</button>

        <button onClick={handleReset}>Reset</button>
      </div>

      <p>
        Status: <strong>{status}</strong>
      </p>

      <p>
        Backend: <strong>{backend}</strong>
      </p>

      {error && (
        <p className="error-message">
          {error}
        </p>
      )}
    </div>
  );
}

export default SimulationControls;