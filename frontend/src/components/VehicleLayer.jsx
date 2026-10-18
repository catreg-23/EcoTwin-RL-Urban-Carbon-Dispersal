function VehicleLayer({
  vehicles = [],
}) {
  return (
    <>
      {vehicles.map((vehicle, index) => {

        const x =
          Number(vehicle.x || 0);

        const y =
          Number(vehicle.y || 0);

        const left =
          5 + ((x + 100) / 300) * 90;

        const top =
          5 + ((100 - y) / 200) * 90;

        return (
          <span
            key={
              vehicle.id || index
            }
            className={
              vehicle.stopped
                ? "sumo-vehicle stopped"
                : "sumo-vehicle moving"
            }
            style={{
              left: `${left}%`,
              top: `${top}%`,
            }}
          >
            🚗
          </span>
        );
      })}
    </>
  );
}

export default VehicleLayer;