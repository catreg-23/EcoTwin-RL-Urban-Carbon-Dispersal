import CO2Chart from '../components/CO2Chart'
import WaitingTimeChart from '../components/WaitingTimeChart'
import MetricsPanel from '../components/MetricsPanel'

function AnalyticsPage({ data }) {
  return (
    <div className="page">

      {/* PAGE HEADER */}
      <div className="page-header">
        <div>
          <h2>Analytics</h2>
          <p>
            Traffic, carbon and pollution analytics
          </p>
        </div>
      </div>

      {/* CURRENT METRICS */}
      <section className="metrics-section">
        <MetricsPanel data={data} />
      </section>

      {/* CO2 ANALYTICS */}
      <section className="dashboard-card analytics-card">
        <div className="section-title">
          <h3>CO₂ Analytics</h3>
          <p>Carbon emission trend during the simulation</p>
        </div>

        <CO2Chart data={data} />
      </section>

      {/* WAITING TIME ANALYTICS */}
      <section className="dashboard-card analytics-card">
        <div className="section-title">
          <h3>Waiting-Time Analytics</h3>
          <p>Vehicle waiting-time trend</p>
        </div>

        <WaitingTimeChart data={data} />
      </section>

      {/* VEHICLE ANALYTICS */}
      <section className="dashboard-card analytics-card">

        <div className="section-title">
          <h3>Vehicle Analytics</h3>
          <p>Current traffic statistics</p>
        </div>

        <div className="analytics-grid">

          <div className="analytics-box">
            <span>Live Vehicles</span>
            <strong>
              {data.vehicle_count ?? 0}
            </strong>
          </div>

          <div className="analytics-box">
            <span>Moving Vehicles</span>
            <strong>
              {data.moving_vehicles ?? 0}
            </strong>
          </div>

          <div className="analytics-box">
            <span>Stopped Vehicles</span>
            <strong>
              {data.stopped_vehicles ?? 0}
            </strong>
          </div>

          <div className="analytics-box">
            <span>Average Speed</span>
            <strong>
              {(data.average_speed ?? 0).toFixed(2)} km/h
            </strong>
          </div>

        </div>

      </section>

      {/* POLLUTION ANALYTICS */}
      <section className="dashboard-card analytics-card">

        <div className="section-title">
          <h3>Pollution / Hotspot Analytics</h3>
          <p>Current pollution and hotspot information</p>
        </div>

        <div className="analytics-grid">

          <div className="analytics-box">
            <span>Total CO₂</span>
            <strong>
              {(data.total_co2 ?? 0).toFixed(2)} kg
            </strong>
          </div>

          <div className="analytics-box">
            <span>Hotspot Level</span>
            <strong>
              {(data.hotspot_level ?? 0).toFixed(2)}%
            </strong>
          </div>

          <div className="analytics-box">
            <span>Waiting Time</span>
            <strong>
              {(data.waiting_time ?? 0).toFixed(2)} s
            </strong>
          </div>

          <div className="analytics-box">
            <span>Total Distance</span>
            <strong>
              {(data.total_distance ?? 0).toFixed(2)} km
            </strong>
          </div>

        </div>

      </section>

      {/* HISTORICAL INFORMATION */}
      <section className="dashboard-card analytics-card">

        <div className="section-title">
          <h3>Historical Simulation Data</h3>
          <p>
            Data points currently available from the backend
          </p>
        </div>

        <div className="history-info">

          <p>
            CO₂ history points:
            <strong>
              {' '}
              {data.co2_history?.length ?? 0}
            </strong>
          </p>

          <p>
            Waiting-time history points:
            <strong>
              {' '}
              {data.waiting_history?.length ?? 0}
            </strong>
          </p>

          <p>
            Current simulation step:
            <strong>
              {' '}
              {data.step ?? 0}
            </strong>
          </p>

        </div>

      </section>

    </div>
  )
}

export default AnalyticsPage