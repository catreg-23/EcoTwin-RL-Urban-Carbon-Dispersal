function WaitingTimeChart({
  data = [],
}) {
  const values =
    data.length
      ? data
      : [30, 35, 28, 42, 38, 45, 35];

  const max = Math.max(...values, 60);

  return (
    <div className="chart-content">

      <div className="chart-heading">
        ◷ Waiting Time (s)
      </div>

      <div className="chart-number">
        24.8
        <span> ↓ -2.7</span>
      </div>

      <div className="bar-chart waiting-bars">

        {values.map((value, index) => (
          <div
            className="bar"
            key={index}
            style={{
              height:
                `${(value / max) * 100}%`,
            }}
          />
        ))}

      </div>

      <div className="chart-axis">
        Time (s)
      </div>

    </div>
  );
}

export default WaitingTimeChart;