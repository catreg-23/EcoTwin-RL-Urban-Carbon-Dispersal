function CO2Chart({ data }) {
  const history = data?.co2_history ?? []

  const values = history.slice(-10)

  const maxCO2 = Math.max(
    ...values.map((item) => item.co2),
    1
  )

  return (
    <div className="dashboard-card">
      <h2>CO₂ Emissions</h2>

      <div className="chart-area">
        {values.length === 0 ? (
          <p>No CO₂ data yet</p>
        ) : (
          values.map((item, index) => (
            <div
              className="chart-bar"
              key={index}
              style={{
                height: `${(item.co2 / maxCO2) * 100}%`,
              }}
              title={`Step ${item.time}: ${item.co2} kg`}
            />
          ))
        )}
      </div>

      <p>CO₂ emissions over simulation time</p>

      <strong>
        Current: {(data?.total_co2 ?? 0).toFixed(2)} kg
      </strong>
    </div>
  )
}

export default CO2Chart