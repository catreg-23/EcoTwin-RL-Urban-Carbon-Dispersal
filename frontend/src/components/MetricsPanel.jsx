function MetricCard({
  icon,
  title,
  value,
  unit,
  change,
  positive = true,
}) {
  return (
    <div className="metric-box">

      <div className="metric-icon">
        {icon}
      </div>

      <div className="metric-content">

        <div className="metric-title">
          {title}
        </div>

        <div className="metric-number">
          {value}
          {unit && (
            <span className="metric-unit">
              {unit}
            </span>
          )}
        </div>

        {change && (
          <div
            className={
              positive
                ? "metric-change positive"
                : "metric-change negative"
            }
          >
            {positive ? "↑" : "↓"} {change}
          </div>
        )}

      </div>

    </div>
  );
}

function MetricsPanel({ state }) {
  return (
    <div className="metrics-wrapper">

      <MetricCard
        icon="🚗"
        title="Total Vehicles"
        value={state.total_vehicles || 14}
        change="+2"
      />

      <MetricCard
        icon="🚗"
        title="Moving Vehicles"
        value={state.moving_vehicles || 10}
        change="+1"
      />

      <MetricCard
        icon="🚗"
        title="Stopped Vehicles"
        value={state.stopped_vehicles || 4}
        change="-1"
        positive={false}
      />

      <MetricCard
        icon="CO₂"
        title="Total CO₂ (g)"
        value={Number(
          state.total_co2 || 87.6
        ).toFixed(1)}
        change="-6.3"
        positive={false}
      />

      <MetricCard
        icon="◷"
        title="Waiting Time (s)"
        value={Number(
          state.waiting_time || 24.8
        ).toFixed(1)}
        change="-2.7"
        positive={false}
      />

      <MetricCard
        icon="🔥"
        title="Hotspot Level"
        value={Number(
          state.hotspot_level || 21.3
        ).toFixed(1)}
        unit="%"
        change="-4.1"
        positive={false}
      />

      <MetricCard
        icon="⏱"
        title="Simulation Time"
        value={state.simulation_time || 12}
        unit="s"
      />

    </div>
  );
}

export default MetricsPanel;