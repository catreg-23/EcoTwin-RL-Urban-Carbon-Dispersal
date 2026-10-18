function MapInfo() {
  return (
    <div className="info-card map-info">

      <h2>
        📍 Map Info
      </h2>

      <div>
        <strong>Network:</strong>
        <span>3 × 3 Grid</span>
      </div>

      <div>
        <strong>Junctions:</strong>
        <span>9</span>
      </div>

      <div>
        <strong>Road Length:</strong>
        <span>100 m (each)</span>
      </div>

      <div>
        <strong>Area:</strong>
        <span>200 × 100 m</span>
      </div>

      <div className="mini-map">

        <span className="node n1" />
        <span className="node n2" />
        <span className="node n3" />

        <span className="node n4" />
        <span className="node n5" />
        <span className="node n6" />

        <span className="node n7" />
        <span className="node n8" />
        <span className="node n9" />

      </div>

    </div>
  );
}

export default MapInfo;