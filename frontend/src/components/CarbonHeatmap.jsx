function CarbonHeatmap({ data }) {
  const hotspot = data?.hotspot_level ?? 0

  const cells = Array.from({ length: 9 }, (_, index) => {
    const variation = (index % 3) * 8
    return Math.min(100, hotspot + variation)
  })

  return (
    <div 
className="dashboard-card">
      <h2>Carbon Heatmap</h2>

      <div 
className="carbon-grid">
        {cells.map((level, index) => (
          <div
            key={index}
className="carbon-cell"
            style={{
              opacity: 0.35 + level / 150,
            }}
            title={`Hotspot: ${level.toFixed(1)}%`}
          >
            {level.toFixed(0)}
          </div>
        ))}
      </div>

      <p>
        Current hotspot level:{' '}
        <strong>{hotspot.toFixed(1)}%</strong>
      </p>
    </div>
  )
}

export default CarbonHeatmap