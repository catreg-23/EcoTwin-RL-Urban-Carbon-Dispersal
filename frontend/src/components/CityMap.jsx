import VehicleLayer from "./VehicleLayer";
import TrafficLightLayer from "./TrafficLightLayer";
import CarbonHeatmap from "./CarbonHeatmap";

function CityMap({ state }) {
  return (
    <div className="city-map">

      <div className="map-header">

        <span>
          🧠 PPO Traffic Control
        </span>

        <span className="map-live">
          ● LIVE
        </span>

      </div>


      <CarbonHeatmap state={state} />


      <div className="roads">

        <div className="horizontal-road road-1" />
        <div className="horizontal-road road-2" />
        <div className="horizontal-road road-3" />
        <div className="horizontal-road road-4" />

        <div className="vertical-road road-5" />
        <div className="vertical-road road-6" />
        <div className="vertical-road road-7" />
        <div className="vertical-road road-8" />

      </div>


      <div className="city-blocks">

        {Array.from({
          length: 9,
        }).map((_, index) => (
          <div
            className={`city-block block-${index + 1}`}
            key={index}
          >
            <div className="building b1" />
            <div className="building b2" />
            <div className="building b3" />
            <div className="tree t1">🌳</div>
            <div className="tree t2">🌳</div>
          </div>
        ))}

      </div>


      <TrafficLightLayer />

      <VehicleLayer
        vehicles={state.vehicles || []}
      />


      {/* Demo vehicles when SUMO hasn't sent vehicles yet */}
      {(!state.vehicles ||
        state.vehicles.length === 0) && (
        <>

          <span className="demo-car car-1">
            🚗
          </span>

          <span className="demo-car car-2">
            🚙
          </span>

          <span className="demo-car car-3">
            🚗
          </span>

          <span className="demo-car car-4">
            🚕
          </span>

          <span className="demo-car car-5">
            🚗
          </span>

          <span className="demo-car car-6">
            🚙
          </span>

        </>
      )}

    </div>
  );
}

export default CityMap;