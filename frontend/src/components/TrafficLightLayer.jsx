function TrafficLightLayer() {
  return (
    <div className="dashboard-card">
      <h2>Traffic Lights</h2>

      <div className="traffic-light">
        <span className="light red"></span>
        <span className="light yellow"></span>
        <span className="light green"></span>
      </div>

      <p className="traffic-status">
        Current Status: Normal
      </p>
    </div>
  )
}

export default TrafficLightLayer