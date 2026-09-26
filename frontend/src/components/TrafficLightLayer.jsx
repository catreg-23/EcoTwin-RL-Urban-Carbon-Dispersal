function TrafficLightLayer({ data }) {
  const stopped = data?.stopped_vehicles ?? 0
  const moving = data?.moving_vehicles ?? 0
  const vehicleCount = data?.vehicle_count ?? 0

  const getLightStatus = () => {
    if (vehicleCount === 0) {
      return "green"
    }

    if (stopped > moving) {
      return "red"
    }

    if (stopped > 0) {
      return "yellow"
    }

    return "green"
  }

  const status = getLightStatus()

  return (
    <div className="dashboard-card traffic-light-card">
      <h2>Traffic Lights</h2>

      <div className="traffic-light-container">
        <div className="traffic-light">
          <div
            className={`light red ${
              status === "red" ? "active" : ""
            }`}
          />

          <div
            className={`light yellow ${
              status === "yellow" ? "active" : ""
            }`}
          />

          <div
            className={`light green ${
              status === "green" ? "active" : ""
            }`}
          />
        </div>

        <div className="traffic-light-info">
          <p>
            Status: <strong>{status.toUpperCase()}</strong>
          </p>

          <p>
            Moving Vehicles: <strong>{moving}</strong>
          </p>

          <p>
            Stopped Vehicles: <strong>{stopped}</strong>
          </p>

          <p>
            Total Vehicles: <strong>{vehicleCount}</strong>
          </p>
        </div>
      </div>
    </div>
  )
}

export default TrafficLightLayer