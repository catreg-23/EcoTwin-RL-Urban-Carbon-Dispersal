function CarbonHeatmap({ state }) {
  const intensity =
    Number(state?.total_co2 || 87.6);

  return (
    <div className="carbon-layer">

      <div
        className="hotspot hotspot-1"
        style={{
          opacity:
            intensity > 100 ? 0.9 : 0.55,
        }}
      />

      <div className="hotspot hotspot-2" />

      <div className="hotspot hotspot-3" />

      <div className="hotspot hotspot-4" />

      <div className="hotspot hotspot-5" />

      <div className="hotspot hotspot-6" />

    </div>
  );
}

export default CarbonHeatmap;