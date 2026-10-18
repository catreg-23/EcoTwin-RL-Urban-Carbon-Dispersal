function CO2Chart({ data = [] }) {
  const values =
    data.length
      ? data
      : [70, 75, 80, 76, 88, 82, 90];

  const max = Math.max(...values, 100);

  return (
    <div className="chart-content">

      <div className="chart-heading">
        🌿 CO₂ Emissions (g)
      </div>

      <div className="chart-number">
        87.6
        <span> ↓ -6.3</span>
      </div>

      <div className="bar-chart">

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

export default CO2Chart;