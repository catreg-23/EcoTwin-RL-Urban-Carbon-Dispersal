import React, { useEffect, useState } from "react";
import "./App.css";

const roads = [
  { x: 18, y: 0, w: 8, h: 100 },
  { x: 46, y: 0, w: 8, h: 100 },
  { x: 74, y: 0, w: 8, h: 100 },

  { x: 0, y: 22, w: 100, h: 8 },
  { x: 0, y: 47, w: 100, h: 8 },
  { x: 0, y: 72, w: 100, h: 8 },
];

const junctions = [
  [22, 26], [50, 26], [78, 26],
  [22, 51], [50, 51], [78, 51],
  [22, 76], [50, 76], [78, 76],
];

function App() {
  const [running, setRunning] = useState(true);
  const [step, setStep] = useState(18);

  const [vehicles, setVehicles] = useState(23);
  const [moving, setMoving] = useState(18);
  const [stopped, setStopped] = useState(5);
  const [co2, setCo2] = useState(146.32);
  const [waiting, setWaiting] = useState(42.7);
  const [hotspot, setHotspot] = useState(34.5);

  useEffect(() => {
    if (!running) return;

    const timer = setInterval(() => {
      setStep((v) => v + 1);

      setCo2((v) => +(v + Math.random() * 3).toFixed(2));
      setWaiting((v) => +(v + (Math.random() - 0.3) * 2).toFixed(1));
      setHotspot((v) =>
        Math.max(10, Math.min(90, +(v + (Math.random() - 0.45) * 2).toFixed(1)))
      );

      setVehicles((v) => Math.max(15, Math.min(35, v + Math.round(Math.random() * 2 - 1))));
      setMoving((v) => Math.max(8, Math.min(30, v + Math.round(Math.random() * 2 - 1))));
      setStopped((v) => Math.max(2, Math.min(10, v + Math.round(Math.random() * 2 - 1))));
    }, 1000);

    return () => clearInterval(timer);
  }, [running]);

  return (
    <div className="dashboard">

      {/* HEADER */}
      <header className="header">
        <div className="brand">
          <div className="leaf">🌿</div>
          <div className="brand-name">EcoTwin</div>
        </div>

        <div className="title-area">
          <h1>Live City Digital Twin</h1>
          <p>Real-time traffic and carbon visualization</p>
        </div>

        <div className="status-box">
          <span className="status-item">
            <span className="green-dot"></span>
            WebSocket:
            <b>Connected</b>
          </span>

          <span className="divider"></span>

          <span className="status-item">
            Simulation:
            <b>{running ? "Running" : "Stopped"}</b>
          </span>
        </div>

        <button
          className="stop-button"
          onClick={() => setRunning(!running)}
        >
          {running ? "■ Stop" : "▶️ Start"}
        </button>
      </header>

      {/* MAIN */}
      <main className="main-layout">

        {/* LEFT PANEL */}
        <aside className="left-panel">

          <MetricCard
            icon="🚗"
            title="Total Vehicles"
            value={vehicles}
            change="↑ +4"
            positive
          />

          <MetricCard
            icon="🚙"
            title="Moving Vehicles"
            value={moving}
            change="↑ +3"
            positive
          />

          <MetricCard
            icon="🚘"
            title="Stopped Vehicles"
            value={stopped}
            change="↓ -1"
            negative
          />

          <MetricCard
            icon="CO₂"
            title="Total CO₂ (g)"
            value={co2}
            change="↑ +12.6"
            negative
          />

          <MetricCard
            icon="◷"
            title="Waiting Time (s)"
            value={waiting}
            change="↑ +6.3"
            negative
          />

          <MetricCard
            icon="🔥"
            title="Hotspot Level"
            value={`${hotspot}%`}
            change="↑ +5.2"
            negative
          />

          <MetricCard
            icon="◷"
            title="Simulation Time"
            value={`${step} s`}
            small={`Step: ${step}`}
          />

        </aside>

        {/* CENTER */}
        <section className="center">

          <CityMap
            step={step}
            running={running}
          />

          <div className="charts-row">
            <Chart
              title="CO₂ Emissions (g)"
              value={co2}
              type="co2"
            />

            <Chart
              title="Waiting Time (s)"
              value={waiting}
              type="waiting"
            />

            <Chart
              title="Hotspot Level (%)"
              value={hotspot}
              type="hotspot"
            />

            <Chart
              title="Vehicle Count"
              value={vehicles}
              type="vehicles"
            />
          </div>

        </section>

        {/* RIGHT PANEL */}
        <aside className="right-panel">

          <div className="side-card">
            <h2>Legend</h2>

            <Legend color="cyan" text="Moving Vehicle" />
            <Legend color="orange" text="Stopped Vehicle" />

            <div className="legend-light">
              <div className="traffic-light">
                <span className="red"></span>
                <span className="yellow"></span>
                <span className="green"></span>
              </div>
              <span>Traffic Light</span>
            </div>

            <div className="hotspot-legend">
              <div className="gradient"></div>
              <span>
                CO₂ Hotspot
                <br />
                (Low → High)
              </span>
            </div>
          </div>

          <div className="side-card map-info">
            <h2>Map Info</h2>

            <p>
              Network: <b>3 × 3 Grid</b>
            </p>

            <p>
              Junctions: <b>9</b>
            </p>

            <p>
              Road Length: <b>100 m (each)</b>
            </p>

            <p>
              Area: <b>200 × 100 m</b>
            </p>
          </div>

        </aside>
      </main>

      {/* LIVE CARD */}
      <div className="live-card">
        <div className="live-icon">▶️</div>
        <div>
          <strong>LIVE</strong>
          <span>City Digital Twin</span>
          <small>
            {running
              ? "Real-time simulation running..."
              : "Simulation paused"}
          </small>
        </div>
      </div>

    </div>
  );
}


/* ---------------- METRIC CARD ---------------- */

function MetricCard({ icon, title, value, change, positive, negative, small }) {
  return (
    <div className="metric-card">

      <div className="metric-icon">
        {icon}
      </div>

      <div className="metric-content">
        <div className="metric-title">
          {title}
        </div>

        <div className="metric-value">
          {value}
        </div>

        {change && (
          <div
            className={
              positive
                ? "metric-change positive"
                : negative
                ? "metric-change negative"
                : "metric-change"
            }
          >
            {change}
          </div>
        )}

        {small && (
          <div className="metric-small">
            {small}
          </div>
        )}
      </div>

    </div>
  );
}


/* ---------------- CITY MAP ---------------- */

function CityMap({ step, running }) {
  const vehicles = [
    { x: 4, y: 26, dir: "h", color: "cyan", speed: 0.8 },
    { x: 31, y: 26, dir: "h", color: "orange", speed: 0.5 },
    { x: 57, y: 26, dir: "h", color: "cyan", speed: 0.7 },
    { x: 88, y: 26, dir: "h", color: "red", speed: 0.45 },

    { x: 10, y: 51, dir: "h", color: "orange", speed: 0.6 },
    { x: 36, y: 51, dir: "h", color: "cyan", speed: 0.9 },
    { x: 63, y: 51, dir: "h", color: "orange", speed: 0.5 },
    { x: 91, y: 51, dir: "h", color: "cyan", speed: 0.8 },

    { x: 3, y: 76, dir: "h", color: "cyan", speed: 0.7 },
    { x: 29, y: 76, dir: "h", color: "orange", speed: 0.45 },
    { x: 55, y: 76, dir: "h", color: "cyan", speed: 0.8 },
    { x: 84, y: 76, dir: "h", color: "orange", speed: 0.55 },

    { x: 22, y: 5, dir: "v", color: "cyan", speed: 0.7 },
    { x: 22, y: 34, dir: "v", color: "orange", speed: 0.4 },
    { x: 22, y: 60, dir: "v", color: "cyan", speed: 0.8 },

    { x: 50, y: 4, dir: "v", color: "orange", speed: 0.5 },
    { x: 50, y: 35, dir: "v", color: "cyan", speed: 0.8 },
    { x: 50, y: 61, dir: "v", color: "orange", speed: 0.4 },

    { x: 78, y: 7, dir: "v", color: "cyan", speed: 0.7 },
    { x: 78, y: 35, dir: "v", color: "orange", speed: 0.45 },
    { x: 78, y: 61, dir: "v", color: "cyan", speed: 0.8 },
  ];

  return (
    <div className="city-map">

      {/* BACKGROUND CITY BLOCKS */}
      <div className="city-background">

        {[0, 1, 2, 3, 4, 5, 6, 7, 8].map((block) => (
          <div className={`city-block block-${block}`} key={block}>
            <div className="building"></div>
            <div className="building small-building"></div>
            <div className="tree tree1"></div>
            <div className="tree tree2"></div>
            <div className="tree tree3"></div>
          </div>
        ))}

      </div>

      {/* CO2 HOTSPOTS */}
      <div className="hotspot h1"></div>
      <div className="hotspot h2"></div>
      <div className="hotspot h3"></div>
      <div className="hotspot h4"></div>

      {/* ROADS */}
      {roads.map((road, i) => (
        <div
          key={i}
          className="road"
          style={{
            left: `${road.x}%`,
            top: `${road.y}%`,
            width: `${road.w}%`,
            height: `${road.h}%`,
          }}
        >
          <div className="road-line"></div>
        </div>
      ))}

      {/* CROSSINGS */}
      {junctions.map(([x, y], i) => (
        <div
          key={i}
          className="crossing"
          style={{
            left: `${x}%`,
            top: `${y}%`,
          }}
        ></div>
      ))}

      {/* TRAFFIC LIGHTS */}
      {junctions.map(([x, y], i) => (
        <div
          key={i}
          className={`map-light light-${i}`}
          style={{
            left: `${x}%`,
            top: `${y}%`,
          }}
        >
          <span className="light-red"></span>
          <span className="light-yellow"></span>
          <span className="light-green"></span>
        </div>
      ))}

      {/* MOVING VEHICLES */}
      {vehicles.map((vehicle, i) => (
        <div
          key={i}
          className={`vehicle vehicle-${vehicle.color}`}
          style={{
            left: `${vehicle.x}%`,
            top: `${vehicle.y}%`,
            transform:
              vehicle.dir === "v"
                ? "rotate(90deg)"
                : "rotate(0deg)",
            animationDuration: running
              ? `${1.5 / vehicle.speed}s`
              : "0s",
          }}
        >
          🚗
        </div>
      ))}

      {/* MAP LABEL */}
      <div className="map-label">
        LIVE TRAFFIC
      </div>

    </div>
  );
}


/* ---------------- LEGEND ---------------- */

function Legend({ color, text }) {
  return (
    <div className="legend-row">
      <span className={`legend-dot ${color}`}></span>
      <span>{text}</span>
    </div>
  );
}


/* ---------------- CHART ---------------- */

function Chart({ title, value, type }) {

  const points = {
    co2: "0,58 15,54 30,48 45,51 60,42 75,47 90,34 105,40 120,28 135,31 150,18 165,25 180,16 195,22 210,12",
    waiting: "0,40 15,38 30,43 45,35 60,48 75,44 90,51 105,40 120,46 135,37 150,45 165,30 180,36 195,27 210,32",
    hotspot: "0,49 15,43 30,45 45,34 60,38 75,29 90,40 105,36 120,42 135,34 150,39 165,28 180,31 195,23 210,27",
    vehicles: "0,54 15,51 30,48 45,42 60,45 75,35 90,40 105,32 120,37 135,25 150,29 165,21 180,26 195,18 210,20",
  };

  return (
    <div className="chart-card">

      <div className="chart-title">
        {title}
      </div>

      <div className="chart-value">
        {typeof value === "number" ? value.toFixed(1) : value}
      </div>

      <svg
        className="chart"
        viewBox="0 0 210 65"
        preserveAspectRatio="none"
      >

        <line x1="0" y1="60" x2="210" y2="60" className="grid-line" />
        <line x1="0" y1="40" x2="210" y2="40" className="grid-line" />
        <line x1="0" y1="20" x2="210" y2="20" className="grid-line" />

        <polyline
          points={points[type]}
          className={`chart-line ${type}`}
          fill="none"
        />

      </svg>

    </div>
  );
}

export default App;