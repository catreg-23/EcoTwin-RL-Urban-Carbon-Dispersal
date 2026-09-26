from __future__ import annotations

import random
import threading
import time
from typing import Any


class Simulation:
    """Central simulation state for the EcoTwin dashboard."""

    def __init__(self) -> None:
        self.status: str = "stopped"
        self.running: bool = False

        self.step: int = 0
        self.time: float = 0.0

        self.vehicles: list[dict[str, Any]] = []

        self.vehicle_count: int = 0
        self.moving_vehicles: int = 0
        self.stopped_vehicles: int = 0

        self.total_co2: float = 0.0
        self.waiting_time: float = 0.0
        self.average_waiting_time: float = 0.0
        self.hotspot_level: float = 0.0

        self.average_speed: float = 0.0
        self.total_distance: float = 0.0

        self.co2_history: list[dict[str, float]] = []
        self.waiting_history: list[dict[str, float]] = []

        self.max_history: int = 100

        self._lock = threading.RLock()

    # ---------------------------------------------------------
    # START
    # ---------------------------------------------------------

    def start(self) -> dict[str, Any]:
        with self._lock:
            self.running = True
            self.status = "running"

            return self.get_state()

    # ---------------------------------------------------------
    # STOP
    # ---------------------------------------------------------

    def stop(self) -> dict[str, Any]:
        with self._lock:
            self.running = False
            self.status = "stopped"

            return self.get_state()

    # ---------------------------------------------------------
    # RESET
    # ---------------------------------------------------------

    def reset(self) -> dict[str, Any]:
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
            self.average_waiting_time = 0.0
            self.hotspot_level = 0.0

            self.average_speed = 0.0
            self.total_distance = 0.0

            self.co2_history = []
            self.waiting_history = []

            return self.get_state()

    # ---------------------------------------------------------
    # ONE SIMULATION STEP
    # ---------------------------------------------------------

    def step_simulation(self) -> dict[str, Any]:

        with self._lock:

            if not self.running:
                return self.get_state()

            self.step += 1
            self.time = float(self.step)

            # ---------------------------------------------
            # VEHICLES
            # ---------------------------------------------

            self.vehicle_count = 9 + random.randint(-2, 3)
            self.vehicle_count = max(1, self.vehicle_count)

            # ---------------------------------------------
            # MOVING / STOPPED
            # ---------------------------------------------

            self.stopped_vehicles = random.randint(
                0,
                min(4, self.vehicle_count),
            )

            self.moving_vehicles = (
                self.vehicle_count - self.stopped_vehicles
            )

            # ---------------------------------------------
            # WAITING TIME
            # ---------------------------------------------

            waiting_increment = (
                self.stopped_vehicles
                * random.uniform(0.5, 2.0)
            )

            self.waiting_time += waiting_increment

            self.average_waiting_time = (
                self.waiting_time / self.vehicle_count
                if self.vehicle_count > 0
                else 0.0
            )

            # ---------------------------------------------
            # CO2
            # ---------------------------------------------

            co2_increment = (
                self.vehicle_count
                * random.uniform(0.05, 0.15)
            )

            self.total_co2 += co2_increment

            # ---------------------------------------------
            # HOTSPOT
            # ---------------------------------------------

            self.hotspot_level = (
                self.stopped_vehicles
                / self.vehicle_count
                * 100.0
            )

            self.hotspot_level = min(
                100.0,
                self.hotspot_level,
            )

            # ---------------------------------------------
            # SPEED
            # ---------------------------------------------

            self.average_speed = (
                self.moving_vehicles
                / self.vehicle_count
                * 40.0
            )

            # ---------------------------------------------
            # DISTANCE
            # ---------------------------------------------

            self.total_distance += (
                self.moving_vehicles
                * random.uniform(0.01, 0.03)
            )

            # ---------------------------------------------
            # VEHICLE DATA
            # ---------------------------------------------

            self.vehicles = self._create_vehicle_data()

            # ---------------------------------------------
            # HISTORY
            # ---------------------------------------------

            self.co2_history.append(
                {
                    "time": float(self.time),
                    "co2": round(self.total_co2, 4),
                }
            )

            self.waiting_history.append(
                {
                    "time": float(self.time),
                    "waiting": round(
                        self.waiting_time,
                        4,
                    ),
                }
            )

            self.co2_history = self.co2_history[
                -self.max_history:
            ]

            self.waiting_history = self.waiting_history[
                -self.max_history:
            ]

            return self.get_state()

    # ---------------------------------------------------------
    # UPDATE
    # ---------------------------------------------------------

    def update(self) -> dict[str, Any]:
        return self.step_simulation()

    # ---------------------------------------------------------
    # CREATE VEHICLES
    # ---------------------------------------------------------

    def _create_vehicle_data(self) -> list[dict[str, Any]]:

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

        vehicles: list[dict[str, Any]] = []

        for index in range(self.vehicle_count):

            route = routes[index % len(routes)]

            x = random.uniform(0, 200)
            y = random.uniform(0, 100)

            stopped = index < self.stopped_vehicles

            speed = (
                0.0
                if stopped
                else random.uniform(5.0, 15.0)
            )

            vehicle_co2 = random.uniform(
                0.01,
                0.05,
            )

            vehicles.append(
                {
                    "id": f"vehicle_{index + 1}",
                    "x": round(x, 2),
                    "y": round(y, 2),
                    "speed": round(speed, 2),
                    "route": route,
                    "stopped": stopped,
                    "waiting_time": round(
                        self.average_waiting_time,
                        2,
                    ),
                    "co2": round(
                        vehicle_co2,
                        4,
                    ),
                }
            )

        return vehicles

    # ---------------------------------------------------------
    # GET STATE
    # ---------------------------------------------------------

    def get_state(self) -> dict[str, Any]:

        with self._lock:

            return {
                "status": self.status,
                "running": self.running,

                "step": self.step,
                "time": round(
                    self.time,
                    2,
                ),

                "vehicles": self.vehicles,

                "vehicle_count": self.vehicle_count,

                "moving_vehicles": (
                    self.moving_vehicles
                ),

                "stopped_vehicles": (
                    self.stopped_vehicles
                ),

                "total_co2": round(
                    self.total_co2,
                    4,
                ),

                "waiting_time": round(
                    self.waiting_time,
                    2,
                ),

                "average_waiting_time": round(
                    self.average_waiting_time,
                    2,
                ),

                "hotspot_level": round(
                    self.hotspot_level,
                    2,
                ),

                "average_speed": round(
                    self.average_speed,
                    2,
                ),

                "total_distance": round(
                    self.total_distance,
                    4,
                ),

                "co2_history": list(
                    self.co2_history
                ),

                "waiting_history": list(
                    self.waiting_history
                ),
            }


# -------------------------------------------------------------
# IMPORTANT:
# Use ONE shared Simulation object.
# -------------------------------------------------------------

simulation = Simulation()