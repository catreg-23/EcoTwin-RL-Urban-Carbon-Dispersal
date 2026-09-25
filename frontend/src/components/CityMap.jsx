function CityMap() {
  return (
    <div className="dashboard-card">
      <h2>City Map</h2>

      <div className="city-map">
        <div className="map-road horizontal-road"></div>
        <div className="map-road vertical-road"></div>

        <div className="map-intersection"></div>
      </div>
    </div>
  )
}

export default CityMap