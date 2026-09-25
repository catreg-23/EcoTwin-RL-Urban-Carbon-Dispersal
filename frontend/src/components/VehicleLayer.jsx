function VehicleLayer() {
  return (
    <div className="dashboard-card">
      <h2>Vehicle Layer</h2>

      <div className="vehicle-stat">
        <span>Active Vehicles</span>
        <strong>0</strong>
      </div>

      <div className="vehicle-stat">
        <span>Moving Vehicles</span>
        <strong>0</strong>
      </div>

      <div className="vehicle-stat">
        <span>Stopped Vehicles</span>
        <strong>0</strong>
      </div>
    </div>
  )
}

export default VehicleLayer
