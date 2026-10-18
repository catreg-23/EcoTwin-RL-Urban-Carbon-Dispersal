function Legend() {
  return (
    <div className="info-card">

      <h2>
        📍 Legend
      </h2>

      <div className="legend-row">
        <span className="legend-circle moving" />
        Moving Vehicle
      </div>

      <div className="legend-row">
        <span className="legend-circle stopped" />
        Stopped Vehicle
      </div>

      <div className="legend-row">
        <span className="traffic-symbol">
          🚦
        </span>
        Traffic Light
      </div>

      <div className="co2-scale">
        <div className="gradient-bar" />

        <div className="gradient-labels">
          <span>CO₂ Hotspot</span>
          <span>Low → High</span>
        </div>
      </div>

    </div>
  );
}

export default Legend;