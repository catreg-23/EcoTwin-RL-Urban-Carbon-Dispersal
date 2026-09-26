function CityMap({ data }) {
  const vehicles = data?.vehicles ?? []

  return (
    <div className="dashboard-card">
      <h2>City Map</h2>

      <div className="city-map">

        <div className="map-road horizontal-road road-1" />
        <div className="map-road horizontal-road road-2" />
        <div className="map-road horizontal-road road-3" />

        <div className="map-road vertical-road road-v1" />
        <div className="map-road vertical-road road-v2" />
        <div className="map-road vertical-road road-v3" />

        <div className="map-intersection i1" />
        <div className="map-intersection i2" />
        <div className="map-intersection i3" />
        <div className="map-intersection i4" />
        <div className="map-intersection i5" />
        <div className="map-intersection i6" />
        <div className="map-intersection i7" />
        <div className="map-intersection i8" />
        <div className="map-intersection i9" />

        {vehicles.map((vehicle) => (
          <div
            key={vehicle.id}
            className={
              vehicle.stopped
                ? 'map-vehicle stopped'
                : 'map-vehicle'
            }
            style={{
              left: `${(vehicle.x / 200) * 100}%`,
              bottom: `${(vehicle.y / 100) * 100}%`,
            }}
            title={`${vehicle.id} - ${vehicle.route}`}
          />
        ))}

      </div>

      <p>
        Vehicles on map: <strong>{vehicles.length}</strong>
      </p>
    </div>
  )
}

export default CityMap