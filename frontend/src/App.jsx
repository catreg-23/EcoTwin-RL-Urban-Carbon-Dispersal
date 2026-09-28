import React, {
  useEffect,
  useState
} from "react";

import CityMap from "./components/CityMap";
import MetricsPanel from "./components/MetricsPanel";
import SimulationControls from "./components/SimulationControls";
import CO2Chart from "./components/CO2Chart";
import WaitingTimeChart from "./components/WaitingTimeChart";

import {
  startSimulation,
  stopSimulation,
  resetSimulation,
  getSimulation
} from "./services/api";

import {
  connectWebSocket
} from "./services/websocket";


const initialData = {
  status: "stopped",
  running: false,
  time: 0,

  vehicle_count: 59,

  total_co2: 467.59,

  waiting_time: 2562247,

  dispersion_score: 0.584,

  pollution_peak: 90895.37,

  co2_history: [],

  waiting_history: []
};


export default function App() {

  const [data, setData] =
    useState(initialData);

  const [backendConnected, setBackendConnected] =
    useState(false);

  const [websocketConnected, setWebsocketConnected] =
    useState(false);


  useEffect(() => {

    getSimulation()
      .then((result) => {
        setData(result);
        setBackendConnected(true);
      })
      .catch(() => {
        setBackendConnected(false);
      });


    const disconnect =
      connectWebSocket(
        (newData) => {
          setData(newData);
          setBackendConnected(true);
        },

        (connected) => {
          setWebsocketConnected(connected);
        }
      );


    return () => {
      disconnect();
    };

  }, []);


  async function handleStart() {
    try {
      const result =
        await startSimulation();

      if (result.state) {
        setData(result.state);
      }

    } catch (error) {
      console.error(error);
      alert(
        "Unable to start simulation. Make sure backend is running on port 8000."
      );
    }
  }


  async function handleStop() {
    try {
      const result =
        await stopSimulation();

      if (result.state) {
        setData(result.state);
      }

    } catch (error) {
      console.error(error);
    }
  }


  async function handleReset() {
    try {
      const result =
        await resetSimulation();

      if (result.state) {
        setData(result.state);
      }

    } catch (error) {
      console.error(error);
    }
  }


  return (
    <div className="dashboard">

      <header className="dashboard-header">

        <div>
          <div className="brand">
            EcoTwin
          </div>

          <h1>
            PPO Urban Traffic & Carbon
            Dispersal Dashboard
          </h1>
        </div>


        <div className="status-area">

          <span
            className={
              backendConnected
                ? "status connected"
                : "status disconnected"
            }
          >
            Backend:{" "}
            {backendConnected
              ? "Connected"
              : "Disconnected"}
          </span>


          <span
            className={
              websocketConnected
                ? "status connected"
                : "status disconnected"
            }
          >
            WebSocket:{" "}
            {websocketConnected
              ? "Connected"
              : "Disconnected"}
          </span>


          <span
            className={
              data.running
                ? "status running"
                : "status stopped"
            }
          >
            Simulation:{" "}
            {data.running
              ? "Running"
              : "Stopped"}
          </span>

        </div>

      </header>


      <SimulationControls
        running={data.running}
        onStart={handleStart}
        onStop={handleStop}
        onReset={handleReset}
      />


      <MetricsPanel data={data} />


      <CityMap
        running={data.running}
      />


      <div className="charts-grid">

        <CO2Chart
          history={data.co2_history}
        />

        <WaitingTimeChart
          history={data.waiting_history}
        />

      </div>


      <footer>
        EcoTwin Urban Carbon Dispersal
        · Live Digital Twin
      </footer>

    </div>
  );
}