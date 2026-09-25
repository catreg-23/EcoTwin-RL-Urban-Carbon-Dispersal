function CarbonHeatmap() {
  const cells = Array.from({ length: 9 }, (_, index) => index + 1)

  return (
    <div className="dashboard-card">
      <h2>Carbon Heatmap</h2>

      <div className="carbon-grid">
        {cells.map((cell) => (
          <div
            className="carbon-cell"
            key={cell}
          >
            {cell}
          </div>
        ))}
      </div>
    </div>
  )
}

export default CarbonHeatmap