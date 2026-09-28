import React, { useEffect, useState } from "react";

import CityMap from "./components/CityMap.jsx";
import {
  startSimulation,
  stopSimulation,
  resetSimulation,
} from "./services/api";

import { connectWebSocket } from " ./services/websocket";

function Dashboard() {
  const [state, setState] = useState({
    running: false,
    time: 0,
    vehicles: [],
    vehicle_count: 50,
    total_co2: 467,
    waiting_time: 26.08,
    dispersion_score: 0.004,
    pollution_risk: 0.000007,
  });

  const [connected, setConnected] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const disconnect = connectWebSocket(
      (data) => {
        setState(data);
      },
      (status) => {
        setConnected(status);
      }
    );

    return () => {
      disconnect();
    };
  }, []);

  const handleStart = async () => {
    try {
      setError("");
      const result = await startSimulation();
      setState(result.state);
    } catch (err) {
      setError(
        "Cannot start simulation. Make sure backend is running on port 8000."
      );
    }
  };

  const handleStop = async () => {
    try {
      setError("");
      const result = await stopSimulation();
      setState(result.state);
    } catch (err) {
      setError("Unable to stop simulation.");
    }
  };

  const handleReset = async () => {
    try {
      setError("");
      const result = await resetSimulation();
      setState(result.state);
    } catch (err) {
      setError("Unable to reset simulation.");
    }
  };

  return (
    <div className="dashboard">

      <header className="header">
        <div>
          <div className="brand">EcoTwin</div>

          <h1>
            PRO Urban Traffic & Carbon Dispersal
          </h1>
        </div>

        <div
          className={
            connected
              ? "connection connected"
              : "connection disconnected"
          }
        >
          ● WebSocket{" "}
          {connected ? "Connected" : "Disconnected"}
        </div>
      </header>

      <section className="control-section">

        <div className="simulation-status">
          Simulation{" "}
          {state.running ? "Running" : "Stopped"}
        </div>

        <div className="buttons">

          <button
            className="start-button"
            onClick={handleStart}
          >
            ▶️ Start PRO Simulation
          </button>

          <button
            className="stop-button"
            onClick={handleStop}
          >
            ■ Stop Simulation
          </button>

          <button
            className="reset-button"
            onClick={handleReset}
          >
            ↻ Reset
          </button>

        </div>

        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

      </section>

      <section className="metrics">

        <div className="metric-card">
          <span>Simulation Time</span>
          <strong>{state.time ?? 0} s</strong>
        </div>

        <div className="metric-card">
          <span>Live Vehicles</span>
          <strong>
            {state.vehicle_count ??
              state.vehicles?.length ??
              0}
          </strong>
        </div>

        <div className="metric-card">
          <span>Total CO₂</span>
          <strong>
            {Number(state.total_co2 ?? 0).toFixed(2)} kg
          </strong>
        </div>

        <div className="metric-card">
          <span>Waiting Burden</span>
          <strong>
            {Number(state.waiting_time ?? 0).toFixed(5)}
          </strong>
        </div>

        <div className="metric-card">
          <span>Dispersion Score</span>
          <strong>
            {Number(
              state.dispersion_score ?? 0
            ).toFixed(5)}
          </strong>
        </div>

        <div className="metric-card">
          <span>Pollution Risk</span>
          <strong>
            {Number(
              state.pollution_risk ?? 0
            ).toFixed(7)}
          </strong>
        </div>

      </section>

      <section className="city-section">

        <h2>Live City Digital Twin</h2>

        <CityMap
          vehicles={state.vehicles || []}
        />

      </section>

    </div>
  );
}

export default Dashboard;