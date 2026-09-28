import React from "react";

function CityMap({ vehicles = [] }) {
  return (
    <div className="city-map">

      {/* Roads */}
      <div className="road road-horizontal road-h1" />
      <div className="road road-horizontal road-h2" />
      <div className="road road-horizontal road-h3" />

      <div className="road road-vertical road-v1" />
      <div className="road road-vertical road-v2" />
      <div className="road road-vertical road-v3" />

      {/* Junctions */}
      <div className="junction j1" />
      <div className="junction j2" />
      <div className="junction j3" />
      <div className="junction j4" />
      <div className="junction j5" />
      <div className="junction j6" />
      <div className="junction j7" />
      <div className="junction j8" />
      <div className="junction j9" />

      {/* Vehicles */}
      {vehicles.map((vehicle) => (
        <div
          key={vehicle.id}
          className="vehicle"
          style={{
            left: `${vehicle.x}%`,
            top: `${vehicle.y}%`,
          }}
          title={vehicle.id}
        >
          🚗
        </div>
      ))}

      <div className="map-label">
        LIVE CITY DIGITAL TWIN
      </div>

      <div className="vehicle-counter">
        🚗 {vehicles.length} vehicles
      </div>

    </div>
  );
}

export default CityMap;