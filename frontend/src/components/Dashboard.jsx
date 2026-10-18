import { useEffect, useState } from "react";

import MetricsPanel from "./MetricsPanel";
import CityMap from "./CityMap";
import Legend from "./Legend";
import MapInfo from "./MapInfo";
import CO2Chart from "./CO2Chart";
import WaitingTimeChart from "./WaitingTimeChart";
import SimulationControls from "./SimulationControls";

import {
  connectWebSocket,
  disconnectWebSocket,
} from "../services/websocket";

function Dashboard() {
  const [connected, setConnected] = useState(false);

  const [simulationRunning, setSimulationRunning] =
    useState(false);

  const [state, setState] = useState({
    total_vehicles: 14,
    moving_vehicles: 10,
    stopped_vehicles: 4,
    total_co2: 87.6,
    waiting_time: 24.8,
    hotspot_level: 21.3,
    simulation_time: 12,
    step: 12,
    vehicles: [],
  });

  const [co2History, setCo2History] = useState([
    75, 82, 78, 90, 81, 86, 79, 84,
    77, 88, 82, 91, 86, 89, 84, 92,
  ]);

  const [waitingHistory, setWaitingHistory] =
    useState([
      28, 31, 29, 34, 37, 32, 39, 42,
      35, 38, 33, 31, 36, 39, 37, 41,
    ]);

  useEffect(() => {
    const socket = connectWebSocket(
      (message) => {
        if (!message) return;

        const data =
          message.data || message;

        if (data.total_vehicles !== undefined) {
          setState((previous) => ({
            ...previous,
            ...data,
          }));

          if (data.total_co2 !== undefined) {
            setCo2History((previous) => [
              ...previous.slice(-24),
              Number(data.total_co2),
            ]);
          }

          if (data.waiting_time !== undefined) {
            setWaitingHistory((previous) => [
              ...previous.slice(-24),
              Number(data.waiting_time),
            ]);
          }

          setSimulationRunning(
            Boolean(data.running)
          );
        }
      },
      setConnected
    );

    return () => {
      disconnectWebSocket(socket);
    };
  }, []);

  return (
    <div className="ecotwin-dashboard">

      {/* HEADER */}
      <header className="top-header">

        <div className="brand-section">

          <div className="eco-logo">
            🌿
          </div>

          <div>
            <h1>EcoTwin</h1>

            <div className="brand-subtitle">
              Live City Digital Twin
            </div>

            <div className="brand-description">
              Real-time traffic and carbon visualization
            </div>
          </div>

        </div>

        <div className="header-status">

          <div className="connection-pill">

            <span
              className={
                connected
                  ? "status-light green"
                  : "status-light red"
              }
            />

            WebSocket:

            <strong>
              {connected
                ? " Connected"
                : " Disconnected"}
            </strong>

          </div>

          <div className="simulation-pill">

            🧠 Simulation:

            <strong>
              {simulationRunning
                ? " Running"
                : " Ready"}
            </strong>

          </div>

          <button className="header-stop">
            ■ &nbsp; Stop
          </button>

        </div>

      </header>


      {/* MAIN */}
      <main className="main-dashboard">

        {/* LEFT */}
        <aside className="metrics-column">

          <MetricsPanel state={state} />

        </aside>


        {/* CENTER */}
        <section className="map-column">

          <CityMap state={state} />

        </section>


        {/* RIGHT */}
        <aside className="information-column">

          <Legend />

          <MapInfo />

        </aside>

      </main>


      {/* BOTTOM */}
      <section className="bottom-dashboard">

        <div className="chart-panel">
          <CO2Chart data={co2History} />
        </div>

        <div className="chart-panel">
          <WaitingTimeChart
            data={waitingHistory}
          />
        </div>

        <div className="chart-panel hotspot-chart">
          <div className="chart-heading">
            🔥 Hotspot Level (%)
          </div>

          <div className="fake-line-chart hotspot-line">
            <span />
          </div>

          <div className="chart-value">
            {Number(
              state.hotspot_level || 21.3
            ).toFixed(1)}%
          </div>
        </div>

        <div className="chart-panel">
          <div className="chart-heading">
            🚗 Vehicle Count
          </div>

          <div className="fake-line-chart vehicle-line">
            <span />
          </div>

          <div className="chart-value">
            {state.total_vehicles || 14}
          </div>
        </div>

        <div className="live-panel">

          <div className="live-circle">
            ▶
          </div>

          <h2>LIVE</h2>

          <strong>
            City Digital Twin
          </strong>

          <p>
            Real-time simulation running...
          </p>

          <div className="pulse-line">
            ~~~~~
          </div>

        </div>

      </section>


      {/* CONTROLS */}
      <SimulationControls
        running={simulationRunning}
      />

    </div>
  );
}

export default Dashboard;