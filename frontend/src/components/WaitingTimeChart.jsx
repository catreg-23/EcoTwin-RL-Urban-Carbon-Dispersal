import React from "react";

export default function WaitingTimeChart({
  history
}) {
  const values =
    history.length > 0
      ? history
      : [2562247, 2562247];

  const max = Math.max(...values, 1);

  const points = values
    .map((value, index) => {
      const x =
        values.length === 1
          ? 50
          : (index / (values.length - 1)) * 100;

      const y =
        95 - (value / max) * 85;

      return `${x}`,`${y}`;
    })
    .join(" ");

  return (
    <div className="chart-card">

      <h2>Waiting-Time Burden</h2>

      <svg
        viewBox="0 0 100 100"
        preserveAspectRatio="none"
        className="chart"
      >
        <polyline
          points={points}
          fill="none"
          stroke="#ff9d42"
          strokeWidth="1.5"
        />
      </svg>

      <div className="chart-value">
        {Math.round(
          values[values.length - 1]
        )}
      </div>

    </div>
  );
}