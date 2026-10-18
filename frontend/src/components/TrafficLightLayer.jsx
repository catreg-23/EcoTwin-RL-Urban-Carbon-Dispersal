function TrafficLight({ number }) {
  return (
    <div
      className={`traffic-light tl-${number}`}
    >
      <span className="red-light" />
      <span className="yellow-light" />
      <span className="green-light" />
    </div>
  );
}

function TrafficLightLayer() {
  return (
    <>
      {Array.from({
        length: 9,
      }).map((_, index) => (
        <TrafficLight
          key={index}
          number={index + 1}
        />
      ))}
    </>
  );
}

export default TrafficLightLayer;