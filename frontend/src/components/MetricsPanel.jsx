function MetricsPanel() {
  return (
    <div className="dashboard-card">
      <h2>Simulation Metrics</h2>

      <div className="metric-row">
        <span>Total CO₂</span>
        <strong>0 kg</strong>
      </div>

      <div className="metric-row">
        <span>Waiting Time</span>
        <strong>0 s</strong>
      </div>

      <div className="metric-row">
        <span>Vehicles</span>
        <strong>0</strong>
      </div>

      <div className="metric-row">
        <span>Hotspot Level</span>
        <strong>0</strong>
      </div>
    </div>
  )
}

export default MetricsPanel