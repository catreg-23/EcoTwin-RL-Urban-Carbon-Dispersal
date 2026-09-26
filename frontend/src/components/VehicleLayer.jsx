function VehicleLayer({ data }) {
  return (
    <div className="dashboard-card">
      <h2>Vehicle Layer</h2>

      <div className="vehicle-stat">
        <span>Active Vehicles</span>
        <strong>{data?.vehicle_count ?? 0}</strong>
      </div>

      <div className="vehicle-stat">
        <span>Moving Vehicles</span>
        <strong>{data?.moving_vehicles ?? 0}</strong>
      </div>

      <div className="vehicle-stat">
        <span>Stopped Vehicles</span>
        <strong>{data?.stopped_vehicles ?? 0}</strong>
      </div>

      <div className="vehicle-list">
        {(data?.vehicles ?? []).map((vehicle) => (
          <div className="vehicle-item" key={vehicle.id}>
            <span>{vehicle.id}</span>
            <span>{vehicle.route}</span>
            <span>
              {vehicle.stopped ? 'Stopped' : 'Moving'}
            </span>
          </div>
        ))}
      </div>
    </div>
  )
}

export default VehicleLayer