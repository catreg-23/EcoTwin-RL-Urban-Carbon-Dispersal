import React from "react";

export default function MetricsPanel({
  data
}) {
  return (
    <div className="metrics-grid">

      <div className="metric-card">
        <span>Simulation Time</span>
        <strong>
          {data.time} s
        </strong>
      </div>

      <div className="metric-card">
        <span>Live Vehicles</span>
        <strong>
          {data.vehicle_count}
        </strong>
      </div>

      <div className="metric-card">
        <span>Total CO₂</span>
        <strong>
          {Number(data.total_co2).toFixed(2)} kg
        </strong>
      </div>

      <div className="metric-card">
        <span>Waiting Burden</span>
        <strong>
          {Math.round(data.waiting_time)}
        </strong>
      </div>

      <div className="metric-card">
        <span>Dispersion Score</span>
        <strong>
          {Number(
            data.dispersion_score
          ).toFixed(3)}
        </strong>
      </div>

      <div className="metric-card">
        <span>Pollution Peak</span>
        <strong>
          {Number(
            data.pollution_peak
          ).toFixed(2)}
        </strong>
      </div>

    </div>
  );
}