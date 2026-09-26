import { useEffect, useState } from 'react'
import './App.css'

import CityMap from './components/CityMap'
import VehicleLayer from './components/VehicleLayer'
import TrafficLightLayer from './components/TrafficLightLayer'
import CarbonHeatmap from './components/CarbonHeatmap'
import MetricsPanel from './components/MetricsPanel'
import CO2Chart from './components/CO2Chart'
import WaitingTimeChart from './components/WaitingTimeChart'
import SimulationControls from './components/SimulationControls'

const API_URL = 'http://127.0.0.1:8000'

function App() {

  const [backendConnected, setBackendConnected] =
    useState(false)

  const [simulationState, setSimulationState] =
    useState({
      status: 'stopped',
      running: false,
      step: 0,
      time: 0,
      vehicle_count: 0,
      moving_vehicles: 0,
      stopped_vehicles: 0,
      total_co2: 0,
      waiting_time: 0,
      average_waiting_time: 0,
      hotspot_level: 0,
      average_speed: 0,
      total_distance: 0,
      vehicles: [],
      co2_history: [],
      waiting_history: [],
    })

  // ---------------------------------------------------------
  // GET BACKEND STATE
  // ---------------------------------------------------------

  const fetchSimulation = async () => {

    try {

      const response = await fetch(
        `${API_URL}/simulation`
      )

      if (!response.ok) {
        throw new Error(
          `HTTP ${response.status}`
        )
      }

      const data = await response.json()

      setSimulationState(data)
      setBackendConnected(true)

    } catch (error) {

      console.error(
        'Backend connection error:',
        error
      )

      setBackendConnected(false)
    }
  }

  // ---------------------------------------------------------
  // CHECK BACKEND + REFRESH DATA
  // ---------------------------------------------------------

  useEffect(() => {

    fetchSimulation()

    const timer = setInterval(
      fetchSimulation,
      1000
    )

    return () => {
      clearInterval(timer)
    }

  }, [])

  // ---------------------------------------------------------
  // AUTOMATIC SIMULATION UPDATE
  // ---------------------------------------------------------

  useEffect(() => {

    if (!simulationState.running) {
      return
    }

    const timer = setInterval(
      async () => {

        try {

          const response = await fetch(
            `${API_URL}/simulation/step`,
            {
              method: 'POST',
            }
          )

          if (!response.ok) {
            throw new Error(
              `Step failed: HTTP ${response.status}`
            )
          }

          const data = await response.json()

          setSimulationState(data)

        } catch (error) {

          console.error(
            'Simulation step error:',
            error
          )
        }

      },
      1000
    )

    return () => {
      clearInterval(timer)
    }

  }, [simulationState.running])

  return (

    <div className="app">

      <header className="app-header">

        <h1>
          EcoTwin Urban Traffic & Carbon Dashboard
        </h1>

        <p>
          Real-time traffic, vehicle,
          waiting-time and CO₂ monitoring
        </p>

      </header>

      <main className="dashboard-grid">

        <section className="dashboard-card">
          <CityMap
            data={simulationState}
          />
        </section>

        <section className="dashboard-card">
          <VehicleLayer
            data={simulationState}
          />
        </section>

        <section className="dashboard-card">
          <TrafficLightLayer
            data={simulationState}
          />
        </section>

        <section className="dashboard-card">
          <CarbonHeatmap
            data={simulationState}
          />
        </section>

        <section className="dashboard-card">
          <MetricsPanel
            data={simulationState}
          />
        </section>

        <section className="dashboard-card">
          <CO2Chart
            data={simulationState}
          />
        </section>

        <section className="dashboard-card">
          <WaitingTimeChart
            data={simulationState}
          />
        </section>

        <section className="dashboard-card">
          <SimulationControls
            data={simulationState}
            onUpdate={fetchSimulation}
          />
        </section>

        <section className="dashboard-card">

          <h2>
            Simulation Status
          </h2>

          <p>
            Status:{' '}

            <strong>
              {simulationState.status}
            </strong>
          </p>

          <p>
            Backend:{' '}

            <strong>
              {backendConnected
                ? 'Connected'
                : 'Not connected'}
            </strong>
          </p>

          <p>
            Simulation Step:{' '}

            <strong>
              {simulationState.step}
            </strong>
          </p>

          <p>
            Vehicles:{' '}

            <strong>
              {simulationState.vehicle_count}
            </strong>
          </p>

          <p>
            CO₂:{' '}

            <strong>
              {simulationState.total_co2.toFixed(2)} kg
            </strong>
          </p>

        </section>

      </main>

    </div>
  )
}

export default App;