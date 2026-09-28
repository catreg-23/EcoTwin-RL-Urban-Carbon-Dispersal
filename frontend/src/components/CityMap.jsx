import React from "react";

const intersections = [
  { id: 1, row: 1, col: 1 },
  { id: 2, row: 1, col: 2 },
  { id: 3, row: 1, col: 3 },

  { id: 4, row: 2, col: 1 },
  { id: 5, row: 2, col: 2 },
  { id: 6, row: 2, col: 3 },

  { id: 7, row: 3, col: 1 },
  { id: 8, row: 3, col: 2 },
  { id: 9, row: 3, col: 3 }
];


export default function CityMap({
  running
}) {
  return (
    <div className="map-card">

      <h2>
        Live City Digital Twin
      </h2>

      <div className="city-map">

        <div className="road horizontal road1"></div>
        <div className="road horizontal road2"></div>
        <div className="road horizontal road3"></div>

        <div className="road vertical road4"></div>
        <div className="road vertical road5"></div>
        <div className="road vertical road6"></div>

        <div className="heat-zone zone1"></div>
        <div className="heat-zone zone2"></div>
        <div className="heat-zone zone3"></div>

        {intersections.map((item) => (
          <div
            key={item.id}
            className="intersection"
            style={{
              gridRow: item.row,
              gridColumn: item.col
            }}
          >
            <div className="traffic-light"></div>
          </div>
        ))}

        {Array.from(
          { length: running ? 25 : 12 }
        ).map((_, index) => (
          <div
            key={index}
            className="vehicle"
            style={{
              left: `${15 + (index * 13) % 70}%`,
              top: `${20 + (index * 17) % 65}%`,
              animationDelay: `${index * 0.15}s`
            }}
          >
            ●
          </div>
        ))}

      </div>

    </div>
  );
}