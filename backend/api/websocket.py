from __future__ import annotations

import random
import threading
from typing import Any


class Simulation:
    """
    Central simulation state manager.

    This version provides a stable backend API for the EcoTwin dashboard.
    It keeps track of vehicles, CO2, waiting time, hotspot level and
    simulation status.

    SUMO can be connected to this class later without changing the
    frontend API.
    """

    def __init__(self) -> None:
        # ---------------------------------------------------------
        # Basic simulation state
        # ---------------------------------------------------------
        self.status: str = "stopped"
        self.running: bool = False
        self.step: int = 0
        self.time: float = 0.0

        # ---------------------------------------------------------
        # Traffic state
        # ---------------------------------------------------------
        self.vehicles: list[dict[str, Any]] = []
        self.vehicle_count: int = 0
        self.moving_vehicles: int = 0
        self.stopped_vehicles: int = 0

        # ---------------------------------------------------------
        # Carbon / pollution state
        # ---------------------------------------------------------
        self.total_co2: float = 0.0
        self.waiting_time: float = 0.0
        self.hotspot_level: float = 0.0

        # ---------------------------------------------------------
        # Extra metrics
        # ---------------------------------------------------------
        self.average_speed: float = 0.0
        self.total_distance: float = 0.0
        self.co2_history: list[dict[str, float]] = []
        self.waiting_history: list[dict[str, float]] = []

        # Maximum number of history points
        self.max_history: int = 100

        # Thread lock for safe access from API/WebSocket
        self._lock = threading.Lock()

    # =============================================================
    # START
    # =============================================================

    def start(self) -> dict[str, Any]:
        """
        Start the simulation.
        """

        with self._lock:
            self.running = True
            self.status = "running"

            return self.get_state()

    # =============================================================
    # STOP
    # =============================================================

    def stop(self) -> dict[str, Any]:
        """
        Stop the simulation.
        """

        with self._lock:
            self.running = False
            self.status = "stopped"

            return self.get_state()

    # =============================================================
    # RESET
    # =============================================================

    def reset(self) -> dict[str, Any]:
        """
        Reset all simulation values.
        """

        with self._lock:
            self.status = "stopped"
            self.running = False

            self.step = 0
            self.time = 0.0

            self.vehicles = []

            self.vehicle_count = 0
            self.moving_vehicles = 0
            self.stopped_vehicles = 0

            self.total_co2 = 0.0
            self.waiting_time = 0.0
            self.hotspot_level = 0.0

            self.average_speed = 0.0
            self.total_distance = 0.0

            self.co2_history = []
            self.waiting_history = []

            return self.get_state()

    # =============================================================
    # STEP SIMULATION
    # =============================================================

    def step_simulation(self) -> dict[str, Any]:
        """
        Advance the simulation by one step.

        This currently generates live demo traffic data.
        The same method can later be connected directly to SUMO.
        """

        with self._lock:

            # If stopped, don't advance simulation
            if not self.running:
                return self.get_state()

            # Advance simulation time
            self.step += 1
            self.time = float(self.step)

            # -----------------------------------------------------
            # Generate traffic
            # -----------------------------------------------------

            base_vehicle_count = 9

            variation = random.randint(-2, 3)

            self.vehicle_count = max(
                0,
                base_vehicle_count + variation
            )

            # -----------------------------------------------------
            # Moving / stopped vehicles
            # -----------------------------------------------------

            self.stopped_vehicles = random.randint(
                0,
                min(4, self.vehicle_count)
            )

            self.moving_vehicles = max(
                0,
                self.vehicle_count - self.stopped_vehicles
            )

            # -----------------------------------------------------
            # Waiting time
            # -----------------------------------------------------

            waiting_increment = (
                self.stopped_vehicles * random.uniform(0.5, 2.0)
            )

            self.waiting_time += waiting_increment

            # -----------------------------------------------------
            # CO2
            # -----------------------------------------------------

            co2_increment = (
                self.vehicle_count * random.uniform(0.05, 0.15)
            )

            self.total_co2 += co2_increment

            # -----------------------------------------------------
            # Hotspot
            # -----------------------------------------------------

            if self.vehicle_count > 0:

                self.hotspot_level = min(
                    100.0,
                    (
                        self.stopped_vehicles
                        / self.vehicle_count
                    ) * 100.0
                )

            else:
                self.hotspot_level = 0.0

            # -----------------------------------------------------
            # Average speed
            # -----------------------------------------------------

            if self.vehicle_count > 0:

                self.average_speed = round(
                    self.moving_vehicles
                    / self.vehicle_count
                    * 40.0,
                    2
                )

            else:
                self.average_speed = 0.0

            # -----------------------------------------------------
            # Distance
            # -----------------------------------------------------

            self.total_distance += (
                self.moving_vehicles
                * random.uniform(0.01, 0.03)
            )

            # -----------------------------------------------------
            # Generate vehicle information
            # -----------------------------------------------------

            self.vehicles = self._create_vehicle_data()

            # -----------------------------------------------------
            # Save history
            # -----------------------------------------------------

            self.co2_history.append(
                {
                    "time": float(self.time),
                    "co2": round(self.total_co2, 4),
                }
            )

            self.waiting_history.append(
                {
                    "time": float(self.time),
                    "waiting": round(self.waiting_time, 4),
                }
            )

            # Keep history small
            if len(self.co2_history) > self.max_history:
                self.co2_history = self.co2_history[
                    -self.max_history:
                ]

            if len(self.waiting_history) > self.max_history:
                self.waiting_history = self.waiting_history[
                    -self.max_history:
                ]

            return self.get_state()

    # =============================================================
    # UPDATE
    # =============================================================

    def update(self) -> dict[str, Any]:
        """
        Update simulation.

        Used by API/WebSocket if required.
        """

        return self.step_simulation()

    # =============================================================
    # CREATE VEHICLES
    # =============================================================

    def _create_vehicle_data(self) -> list[dict[str, Any]]:
        """
        Create vehicle positions for the dashboard.

        These positions are suitable for the frontend map.
        """

        vehicles: list[dict[str, Any]] = []

        routes = [
            "NS",
            "SN",
            "EW",
            "WE",
            "NE",
            "NW",
            "SE",
            "SW",
        ]

        for index in range(self.vehicle_count):

            route = routes[index % len(routes)]

            # Simple 3x3-grid style coordinates
            x = random.uniform(0.0, 200.0)
            y = random.uniform(0.0, 100.0)

            is_stopped = index < self.stopped_vehicles

            if is_stopped:
                speed = 0.0
            else:
                speed = random.uniform(5.0, 15.0)

            vehicles.append(
                {
                    "id": f"vehicle_{index + 1}",
                    "x": round(x, 2),
                    "y": round(y, 2),
                    "speed": round(speed, 2),
                    "route": route,
                    "stopped": is_stopped,
                    "co2": round(
                        random.uniform(0.01, 0.05),
                        4,
                    ),
                }
            )

        return vehicles

    # =============================================================
    # GET STATE
    # =============================================================

    def get_state(self) -> dict[str, Any]:
        """
        Return complete simulation state.

        This is the most important method for the frontend.
        """

        return {
            # Basic status
            "status": self.status,
            "running": self.running,
            "step": self.step,
            "time": round(self.time, 2),

            # Vehicles
            "vehicles": self.vehicles,
            "vehicle_count": self.vehicle_count,
            "moving_vehicles": self.moving_vehicles,
            "stopped_vehicles": self.stopped_vehicles,

            # Carbon
            "total_co2": round(self.total_co2, 4),

            # Waiting
            "waiting_time": round(self.waiting_time, 2),

            # Hotspot
            "hotspot_level": round(
                self.hotspot_level,
                2,
            ),

            # Other metrics
            "average_speed": round(
                self.average_speed,
                2,
            ),

            "total_distance": round(
                self.total_distance,
                4,
            ),

            # Charts
            "co2_history": list(self.co2_history),
            "waiting_history": list(
                self.waiting_history
            ),
        }


# =============================================================
# GLOBAL SIMULATION INSTANCE
# =============================================================
#
# IMPORTANT:
# websocket.py and main.py should use this SAME object.
#

simulation = Simulation()