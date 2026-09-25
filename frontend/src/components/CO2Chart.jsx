function CO2Chart() {
  return (
    <div className="dashboard-card">
      <h2>CO₂ Emissions</h2>

      <div className="chart-area">
        <div className="chart-bar bar-1"></div>
        <div className="chart-bar bar-2"></div>
        <div className="chart-bar bar-3"></div>
        <div className="chart-bar bar-4"></div>
        <div className="chart-bar bar-5"></div>
      </div>

      <p>CO₂ emissions over simulation time</p>
    </div>
  )
}

export default CO2Chart