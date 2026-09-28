import SimulationControls from '../components/SimulationControls'

function SimulationPage({ data, onUpdate }) {
  return (
    <div className="page">

      {/* PAGE HEADER */}
      <div className="page-header">
        <div>
          <h2>Simulation Control</h2>
          <p>
            Start, stop, step and reset the EcoTwin simulation
          </p>
        </div>

        <div className="simulation-status">
          <span
            className={
              data.running
                ? 'status-dot running'
                : 'status-dot stopped'
            }
          ></span> 

          {data.running
            ? 'Running'
            : 'Stopped'}
        </div>
      </div>

      {/* CONTROLS */}
      <section className="dashboard-card simulation-control-card">

        <h3>Simulation Controls</h3>

        <SimulationControls
          data={data}
          onUpdate={onUpdate}
        />

      </section>

      {/* SIMULATION INFORMATION */}
      <section className="dashboard-card">

        <h3>Simulation Information</h3>

        <div className="simulation-info-grid">

          <div className="info-box">
            <span>Status</span>
            <strong>
              {data.status ?? 'stopped'}
            </strong>
          </div>

          <div className="info-box">
            <span>Simulation Step</span>
            <strong>
              {data.step ?? 0}
            </strong>
          </div>

          <div className="info-box">
            <span>Simulation Time</span>
            <strong>
              {(data.time ?? 0).toFixed(0)} s
            </strong>
          </div>

          <div className="info-box">
            <span>Vehicles</span>
            <strong>
              {data.vehicle_count ?? 0}
            </strong>
          </div>

        </div>

      </section>

      {/* CURRENT METRICS */}
      <section className="dashboard-card">

        <h3>Current Simulation Metrics</h3>

        <div className="simulation-info-grid">

          <div className="info-box">
            <span>Total CO₂</span>
            <strong>
              {(data.total_co2 ?? 0).toFixed(2)} kg
            </strong>
          </div>

          <div className="info-box">
            <span>Waiting Time</span>
            <strong>
              {(data.waiting_time ?? 0).toFixed(2)} s
            </strong>
          </div>

          <div className="info-box">
            <span>Moving Vehicles</span>
            <strong>
              {data.moving_vehicles ?? 0}
            </strong>
          </div>

          <div className="info-box">
            <span>Stopped Vehicles</span>
            <strong>
              {data.stopped_vehicles ?? 0}
            </strong>
          </div>

          <div className="info-box">
            <span>Average Speed</span>
            <strong>
              {(data.average_speed ?? 0).toFixed(2)} km/h
            </strong>
          </div>

          <div className="info-box">
            <span>Hotspot Level</span>
            <strong>
              {(data.hotspot_level ?? 0).toFixed(2)}%
            </strong>
          </div>

        </div>

      </section>

    </div>
  )
}

export default SimulationPage