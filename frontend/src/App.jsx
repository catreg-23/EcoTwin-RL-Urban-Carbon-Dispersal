import { useCallback, useEffect, useState } from "react";
import "./App.css";

const API = "http://127.0.0.1:8000";
const WS = "ws://127.0.0.1:8000/ws";

function Metric({ label, value, unit = "" }) {
  return (
    <div className="metric">
      <div className="metric-label">{label}</div>
      <div className="metric-value">
        {value}<span className="metric-unit">{unit}</span>
      </div>
    </div>
  );
}

function CityMap({ data }) {
  const bounds = data.bounds || {
    minX: 0, minY: 0, maxX: 200, maxY: 200,
  };

  const width = Math.max(bounds.maxX - bounds.minX, 1);
  const height = Math.max(bounds.maxY - bounds.minY, 1);

  const point = (x, y) => ({
    x: 30 + ((x - bounds.minX) / width) * 940,
    y: 30 + ((bounds.maxY - y) / height) * 540,
  });

  return (
    <svg
      className="city-map"
      viewBox="0 0 1000 600"
      role="img"
      aria-label="Live SUMO road network with moving vehicles and traffic lights"
    >
      <rect width="1000" height="600" fill="#101b29" />

      {data.roads?.map((road) => {
        const points = road.points.map(([x, y]) => {
          const p = point(x, y);
          return `${p.x},${p.y}`;
        }).join(" ");

        return (
          <g key={road.id}>
            <polyline
              points={points}
              fill="none"
              stroke="#435267"
              strokeWidth="13"
              strokeLinejoin="round"
            />
            <polyline
              points={points}
              fill="none"
              stroke="#a5b4c5"
              strokeWidth="1"
              strokeDasharray="5 7"
              opacity="0.5"
            />
          </g>
        );
      })}

      {data.signals?.map((signal) => {
        const p = point(signal.x, signal.y);
        const chars = [...(signal.state || "r")];
        const green = chars.some((c) => c === "G" || c === "g");
        const yellow = !green && chars.some(
          (c) => c === "y" || c === "Y"
        );
        const color = green ? "#35e58b" : yellow ? "#facc15" : "#fb5555";

        return (
          <g key={signal.id}>
            <circle
              cx={p.x}
              cy={p.y}
              r="11"
              fill="#07111c"
              stroke={color}
              strokeWidth="3"
            />
            <circle cx={p.x} cy={p.y} r="4" fill={color} />
            <text
              x={p.x + 13}
              y={p.y - 12}
              fontSize="12"
              fill="#ffffff"
            >
              {signal.id}
            </text>
          </g>
        );
      })}

      {data.vehicles?.map((vehicle) => {
        const p = point(vehicle.x, vehicle.y);

        return (
          <g key={vehicle.id}>
            <circle
              cx={p.x}
              cy={p.y}
              r="7"
              fill={vehicle.speed > 0.1 ? "#53c8ff" : "#ffad66"}
              stroke="#ffffff"
              strokeWidth="1"
            />
            <title>
              {vehicle.id} — {vehicle.speed} m/s — CO₂ {vehicle.co2} mg/s
            </title>
          </g>
        );
      })}
    </svg>
  );
}

export default function App() {
  const [data, setData] = useState({
    status: "connecting",
    time: 0,
    vehicle_count: 0,
    moving_vehicles: 0,
    stopped_vehicles: 0,
    total_co2: 0,
    co2_rate: 0,
    waiting_time: 0,
    average_speed: 0,
    vehicles: [],
    signals: [],
    roads: [],
    bounds: null,
    error: null,
  });

  const [connection, setConnection] = useState("Connecting");
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  useEffect(() => {
    let socket;
    let retry;
    let cancelled = false;

    function connect() {
      if (cancelled) return;

      socket = new WebSocket(WS);

      socket.onopen = () => setConnection("Connected");

      socket.onmessage = (event) => {
        try {
          setData(JSON.parse(event.data));
        } catch {
          // Ignore invalid WebSocket messages.
        }
      };

      socket.onerror = () => setConnection("Connection error");

      socket.onclose = () => {
        setConnection("Disconnected");
        if (!cancelled) retry = setTimeout(connect, 1500);
      };
    }

    connect();

    return () => {
      cancelled = true;
      clearTimeout(retry);
      if (socket) {
        socket.onclose = null;
        socket.close();
      }
    };
  }, []);

  const control = useCallback(async (action) => {
    setBusy(true);
    setMessage("");

    try {
      const response = await fetch(`${API}/simulation/${action}`, {
        method: "POST",
        headers:{Accept: "application/json"},
      });

      const result = await response.json();

      if (!response.ok) {
        throw new Error(result.detail || "Simulation request failed");
      }

      setMessage(result.message || `Simulation ${action} requested`);
    } catch (error) {
      setMessage(`Error: ${error.message}. Check that the backend is running.`);
    } finally {
      setBusy(false);
    }
  }, []);

  const running = data.status === "running" || data.status === "starting";

  return (
    <main className="dashboard">
      <header className="topbar">
        <div>
          <div className="eyebrow">URBAN DIGITAL TWIN</div>
          <h1>EcoTwin</h1>
          <p>Reinforcement Learning for Urban Carbon Dispersal</p>
        </div>
        <div className="connection">
          <span className={connection === "Connected" ? "dot online" : "dot"} />
          WebSocket: {connection}
        </div>
      </header>

      <section className="controls">
        <div>
          <h2>Live City Simulation</h2>
          <span className="subtle">
            SUMO + TraCI · {data.status}
          </span>
        </div>
        <div className="button-row">
          <button
            className="start-button"
            disabled={busy || running}
            onClick={() => control("start")}
          >
            ▶️ Start Simulation
          </button>
          <button
            className="stop-button"
            disabled={busy || data.status === "stopped"}
            onClick={() => control("stop")}
          >
            ■ Stop Simulation
          </button>
        </div>
      </section>

      {message && <p className="message">{message}</p>}
      {data.error && <p className="error">{data.error}</p>}

      <section className="metrics">
        <Metric label="Simulation Time" value={Number(data.time || 0).toFixed(0)} unit=" s" />
        <Metric label="Vehicles" value={data.vehicle_count} />
        <Metric label="Moving" value={data.moving_vehicles} />
        <Metric label="Stopped" value={data.stopped_vehicles} />
        <Metric label="CO₂ Rate" value={Number(data.co2_rate || 0).toFixed(3)} unit=" g/s" />
        <Metric label="Total CO₂" value={Number(data.total_co2 || 0).toFixed(2)} unit=" g" />
        <Metric label="Waiting Time" value={Number(data.waiting_time || 0).toFixed(1)} unit=" s" />
        <Metric label="Average Speed" value={Number(data.average_speed || 0).toFixed(2)} unit=" m/s" />
      </section>

      <section className="panel map-panel">
        <div className="panel-heading">
          <div>
            <h2>Live Traffic Network</h2>
            <p>Actual vehicle coordinates and SUMO traffic signals</p>
          </div>
          <span className="live-label">
            {running ? "● LIVE" : "● STANDBY"}
          </span>
        </div>

        <CityMap data={data} />

        <div className="legend">
          <span><i className="blue" /> Moving vehicle</span>
          <span><i className="orange" /> Stopped vehicle</span>
          <span><i className="green" /> Green signal</span>
          <span><i className="red" /> Red signal</span>
        </div>
      </section>

      <section className="bottom-grid">
        <div className="panel">
          <h2>CO₂ Emissions</h2>
          <div className="big-number">{Number(data.co2_rate || 0).toFixed(3)} <small>g/s</small></div>
          <p className="subtle">Current emission rate from vehicles in SUMO</p>
          <div className="bar-track">
            <div
              className="bar-fill"
              style={{
                width: `${Math.min(100, Number(data.co2_rate || 0) * 2)}%`,
              }}
            />
          </div>
          <p>Total simulated emissions: {Number(data.total_co2 || 0).toFixed(2)} g</p>
        </div>

        <div className="panel">
          <h2>Traffic Signals</h2>
          {data.signals?.length ? (
            <div className="signal-list">
              {data.signals.map((signal) => {
                const chars = [...(signal.state || "r")];
                const color = chars.some((c) => c === "G" || c === "g")
                  ? "green"
                  : chars.some((c) => c === "y" || c === "Y")
                    ? "yellow" : "red";

                return (
                  <div className="signal-row" key={signal.id}>
                    <span>{signal.id}</span>
                    <span className={`signal-state ${color}`}>
                      {color.toUpperCase()}
                    </span>
                    <span className="subtle">Phase {signal.phase}</span>
                  </div>
                );
              })}
            </div>
          ) : (
            <p className="subtle">Start the simulation to load signal states.</p>
          )}
        </div>
      </section>
    </main>
  );
}