function MetricsPanel({ data }) {
  return (
    <div className="dashboard-card">
      <h2>Simulation Metrics</h2>

      <div className="metric-row">
        <span>Total CO₂</span>
        <strong>
          {(data?.total_co2 ?? 0).toFixed(2)} kg
        </strong>
      </div>

      <div className="metric-row">
        <span>Waiting Time</span>
        <strong>
          {(data?.waiting_time ?? 0).toFixed(2)} s
        </strong>
      </div>

      <div className="metric-row">
        <span>Vehicles</span>
        <strong>
          {data?.vehicle_count ?? 0}
        </strong>
      </div>

      <div className="metric-row">
        <span>Hotspot Level</span>
        <strong>
          {(data?.hotspot_level ?? 0).toFixed(1)}%
        </strong>
      </div>

      <div className="metric-row">
        <span>Average Speed</span>
        <strong>
          {(data?.average_speed ?? 0).toFixed(1)}
        </strong>
      </div>

      <div className="metric-row">
        <span>Total Distance</span>
        <strong>
          {(data?.total_distance ?? 0).toFixed(2)}
        </strong>
      </div>
    </div>
  )
}

export default MetricsPanel