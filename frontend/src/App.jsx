import './App.css'

import CityMap from './components/CityMap'
import VehicleLayer from './components/VehicleLayer'
import TrafficLightLayer from './components/TrafficLightLayer'
import CarbonHeatmap from './components/CarbonHeatmap'
import MetricsPanel from './components/MetricsPanel'
import CO2Chart from './components/CO2Chart'
import WaitingTimeChart from './components/WaitingTimeChart'
import SimulationControls from './components/SimulationControls'

function App() {
  return (
    <div className="app">
      <header className="app-header">
        <h1>EcoTwin Urban Traffic & Carbon Dashboard</h1>
        <p>
          Real-time traffic, vehicle, waiting-time and CO₂ monitoring
        </p>
      </header>

      <main className="dashboard-grid">

        <section className="dashboard-card">
          <CityMap />
        </section>

        <section className="dashboard-card">
          <VehicleLayer />
        </section>

        <section className="dashboard-card">
          <TrafficLightLayer />
        </section>

        <section className="dashboard-card">
          <CarbonHeatmap />
        </section>

        <section className="dashboard-card">
          <MetricsPanel />
        </section>

        <section className="dashboard-card">
          <CO2Chart />
        </section>

        <section className="dashboard-card">
          <WaitingTimeChart />
        </section>

        <section className="dashboard-card">
          <SimulationControls />
        </section>

        <section className="dashboard-card">
          <h2>Simulation Status</h2>
          <p>Waiting for backend connection...</p>
        </section>

      </main>
    </div>
  )
}

export default App