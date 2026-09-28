import CityMap from '../components/CityMap'
import VehicleLayer from '../components/VehicleLayer'
import TrafficLightLayer from '../components/TrafficLightLayer'
import CarbonHeatmap from '../components/CarbonHeatmap'
import MetricsPanel from '../components/MetricsPanel'
import CO2Chart from '../components/CO2Chart'
import WaitingTimeChart from '../components/WaitingTimeChart'
import SimulationControls from '../components/SimulationControls'

function DashboardPage({ data, onUpdate }) {
  return (
    <div className="page">

      {/* PAGE HEADER */}
      <div className="page-header">
        <div>
          <h2>Live City Digital Twin</h2>
          <p>
            Real-time urban traffic and carbon monitoring
          </p>
        </div>

        <div className="live-status">
          <span className="status-dot"></span>
          Live
        </div>
      </div>

      {/* LIVE METRICS */}
      <section className="metrics-section">
        <MetricsPanel data={data} />
      </section>

      {/* CITY MAP */}
      <section className="dashboard-card city-map-card">
        <CityMap data={data} />
      </section>

      {/* VEHICLES + TRAFFIC LIGHTS */}
      <div className="two-column">

        <section className="dashboard-card">
          <VehicleLayer data={data} />
        </section>

        <section className="dashboard-card">
          <TrafficLightLayer data={data} />
        </section>

      </div>

      {/* CO2 HEATMAP */}
      <section className="dashboard-card">
        <CarbonHeatmap data={data} />
      </section>

      {/* CHARTS */}
      <div className="two-column">

        <section className="dashboard-card">
          <CO2Chart data={data} />
        </section>

        <section className="dashboard-card">
          <WaitingTimeChart data={data} />
        </section>

      </div>

      {/* SIMULATION CONTROLS */}
      <section className="dashboard-card simulation-control-card">
        <SimulationControls
          data={data}
          onUpdate={onUpdate}
        />
      </section>

    </div>
  )
}

export default DashboardPage
