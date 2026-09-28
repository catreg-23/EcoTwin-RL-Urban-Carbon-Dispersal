import React from "react";

export default function CO2Chart({
  history
}) {
  const values =
    history.length > 0
      ? history
      : [467, 467, 468, 468, 469];

  const max = Math.max(...values, 500);
  const min = Math.min(...values, 0);

  const points = values
    .map((value, index) => {
      const x =
        values.length === 1
          ? 50
          : (index / (values.length - 1)) * 100;

      const y =
        95 -
        ((value - min) /
          (max - min || 1)) *
          85;

      return `${x}`,`${y}`;
    })
    .join(" ");

  return (
    <div className="chart-card">

      <h2>Live CO₂</h2>

      <svg
        viewBox="0 0 100 100"
        preserveAspectRatio="none"
        className="chart"
      >
        <polyline
          points={points}
          fill="none"
          stroke="#35d9ff"
          strokeWidth="1.5"
        />
      </svg>

      <div className="chart-value">
        {values[
          values.length - 1
        ].toFixed(2)} kg
      </div>

    </div>
  );
}