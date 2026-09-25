from __future__ import annotations

import time
from typing import Any


class Simulation:
    """
    Simulation state manager for the EcoTwin RL Urban Carbon Dispersal project.

    This version provides a working backend simulation state for the
    frontend dashboard.

    The generated vehicle and pollution values are currently demo/backend
    values. They can later be replaced with real SUMO TraCI data.
    """

    def __init__(self) -> None:
        # ==============================================================
        # BASIC SIMULATION STATE
        # ==============================================================

        self.step = 0
        self.running = False
        self.status = "stopped"

        self.start_time: float | None = None

        # ==============================================================
        # TRAFFIC DATA
        # ==============================================================

        self.vehicles = 0
        self.waiting_time = 0.0
        self.average_waiting_time = 0.0

        # ==============================================================
        # CARBON / POLLUTION DATA
        # ==============================================================

        self.total_co2 = 0.0
        self.carbon_level = 0.0
        self.hotspot_level = 0.0

        # ==============================================================
        # VEHICLE INFORMATION
        # ==============================================================

        self.vehicle_data: list[dict[str, Any]] = []

        # ==============================================================
        # UPDATE TIME
        # ==============================================================

        self.last_update = time.time()

    # ==============================================================
    # START SIMULATION
    # ==============================================================

    def start(self) -> dict[str, Any]:
        """
        Start the simulation.
        """

        if not self.running:
            self.running = True
            self.status = "running"

            if self.start_time is None:
                self.start_time = time.time()

        return self.get_state()

    # ==============================================================
    # STOP SIMULATION
    # ==============================================================

    def stop(self) -> dict[str, Any]:
        """
        Stop the simulation.
        """

        self.running = False
        self.status = "stopped"

        return self.get_state()

    # ==============================================================
    # RESET SIMULATION
    # ==============================================================

    def reset(self) -> dict[str, Any]:
        """
        Reset the simulation to its initial state.
        """

        self.step = 0
        self.running = False
        self.status = "stopped"

        self.start_time = None

        self.vehicles = 0
        self.waiting_time = 0.0
        self.average_waiting_time = 0.0

        self.total_co2 = 0.0
        self.carbon_level = 0.0
        self.hotspot_level = 0.0

        self.vehicle_data = []

        self.last_update = time.time()

        return self.get_state()

    # ==============================================================
    # PERFORM ONE SIMULATION STEP
    # ==============================================================

    def step_simulation(self) -> dict[str, Any]:
        """
        Advance the simulation by one step.

        The current values are backend/demo values.
        They can later be replaced by real SUMO TraCI values.
        """

        # Increase simulation step.
        self.step += 1

        # --------------------------------------------------------------
        # Only generate active traffic data when simulation is running.
        # --------------------------------------------------------------

        if self.running:
            # ----------------------------------------------------------
            # NUMBER OF VEHICLES
            # ----------------------------------------------------------

            self.vehicles = 9

            # ----------------------------------------------------------
            # WAITING TIME
            # ----------------------------------------------------------

            self.waiting_time = round(
                min(self.step * 0.5, 60.0),
                2,
            )

            # ----------------------------------------------------------
            # AVERAGE WAITING TIME
            # ----------------------------------------------------------

            if self.vehicles > 0:
                self.average_waiting_time = round(
                    self.waiting_time / self.vehicles,
                    2,
                )
            else:
                self.average_waiting_time = 0.0

            # ----------------------------------------------------------
            # TOTAL CO2
            # ----------------------------------------------------------

            self.total_co2 = round(
                self.step * 1.25,
                2,
            )

            # ----------------------------------------------------------
            # CARBON LEVEL
            # ----------------------------------------------------------

            self.carbon_level = round(
                min(self.total_co2 / 10.0, 100.0),
                2,
            )

            # ----------------------------------------------------------
            # HOTSPOT LEVEL
            # ----------------------------------------------------------

            self.hotspot_level = round(
                min(self.carbon_level * 0.8, 100.0),
                2,
            )

            # ----------------------------------------------------------
            # VEHICLE DATA
            # ----------------------------------------------------------

            self.vehicle_data = self._create_vehicle_data()

        else:
            # Simulation stopped.
            self.vehicles = 0
            self.waiting_time = 0.0
            self.average_waiting_time = 0.0
            self.total_co2 = 0.0
            self.carbon_level = 0.0
            self.hotspot_level = 0.0
            self.vehicle_data = []

        self.last_update = time.time()

        return self.get_state()

    # ==============================================================
    # GET CURRENT STATE
    # ==============================================================

    def get_state(self) -> dict[str, Any]:
        """
        Return the complete current simulation state.
        """

        return {
            "status": self.status,
            "running": self.running,

            "step": self.step,
            "time": self.step,

            "vehicles": self.vehicles,

            "waiting_time": round(
                self.waiting_time,
                2,
            ),

            "average_waiting_time": round(
                self.average_waiting_time,
                2,
            ),

            "total_co2": round(
                self.total_co2,
                2,
            ),

            "carbon_level": round(
                self.carbon_level,
                2,
            ),

            "hotspot_level": round(
                self.hotspot_level,
                2,
            ),

            "vehicle_data": self.vehicle_data,

            "last_update": self.last_update,
        }

    # ==============================================================
    # CREATE VEHICLE DATA
    # ==============================================================

    def _create_vehicle_data(self) -> list[dict[str, Any]]:
        """
        Create vehicle information for the frontend.

        This currently generates demo vehicle positions.
        Later this can be replaced with actual SUMO vehicle data.
        """

        vehicles: list[dict[str, Any]] = []

        for vehicle_id in range(self.vehicles):
            # ----------------------------------------------------------
            # Vehicle position
            # ----------------------------------------------------------

            x = round(
                (self.step * 2 + vehicle_id * 20) % 200,
                2,
            )

            y = round(
                50 + ((vehicle_id % 5) * 20),
                2,
            )

            # ----------------------------------------------------------
            # Vehicle speed
            # ----------------------------------------------------------

            speed = round(
                10 + (vehicle_id % 5),
                2,
            )

            # ----------------------------------------------------------
            # Vehicle waiting time
            # ----------------------------------------------------------

            waiting_time = round(
                self.average_waiting_time,
                2,
            )

            # ----------------------------------------------------------
            # Vehicle CO2
            # ----------------------------------------------------------

            co2 = round(
                1.0 + vehicle_id * 0.1,
                2,
            )

            vehicles.append(
                {
                    "id": f"vehicle_{vehicle_id + 1}",
                    "x": x,
                    "y": y,
                    "speed": speed,
                    "waiting_time": waiting_time,
                    "co2": co2,
                }
            )

        return vehicles

    # ==============================================================
    # UPDATE
    # ==============================================================

    def update(self) -> dict[str, Any]:
        """
        Update the simulation.

        If the simulation is running, perform one step.
        Otherwise return the current state.
        """

        if self.running:
            return self.step_simulation()

        return self.get_state()


# ==================================================================
# SHARED SIMULATION INSTANCE
# ==================================================================

simulation = Simulation()