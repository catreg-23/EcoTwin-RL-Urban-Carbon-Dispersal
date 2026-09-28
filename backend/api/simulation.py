from __future__ import annotations

import asyncio
import random
from typing import Any


class Simulation:
    def __init__(self) -> None:
        self.running = False
        self.step = 0
        self.time = 0.0

        self.vehicle_count = 50
        self.total_co2 = 467.0
        self.waiting_time = 26.08
        self.hotspot_level = 0.004
        self.pollution_risk = 0.000007

        self.vehicles: list[dict[str, Any]] = []

        self._task: asyncio.Task | None = None

        self._create_vehicles()

    def _create_vehicles(self) -> None:
        self.vehicles = []

        directions = [
            "east",
            "west",
            "north",
            "south",
        ]

        for i in range(self.vehicle_count):
            direction = directions[i % len(directions)]

            if direction == "east":
                x = random.uniform(0, 10)
                y = random.uniform(35, 65)

            elif direction == "west":
                x = random.uniform(90, 100)
                y = random.uniform(35, 65)

            elif direction == "north":
                x = random.uniform(35, 65)
                y = random.uniform(0, 10)

            else:
                x = random.uniform(35, 65)
                y = random.uniform(90, 100)

            self.vehicles.append(
                {
                    "id": f"vehicle-{i + 1}",
                    "x": x,
                    "y": y,
                    "direction": direction,
                    "speed": random.uniform(0.35, 0.75),
                }
            )

    async def start(self) -> None:
        if self.running:
            return

        self.running = True

        if self._task is None or self._task.done():
            self._task = asyncio.create_task(self._simulation_loop())

    async def stop(self) -> None:
        self.running = False

    async def reset(self) -> None:
        self.running = False
        self.step = 0
        self.time = 0.0
        self.total_co2 = 467.0
        self.waiting_time = 26.08
        self.hotspot_level = 0.004
        self.pollution_risk = 0.000007

        self._create_vehicles()

    async def step_once(self) -> None:
        self._move_vehicles()
        self._update_metrics()

        self.step += 1
        self.time = round(self.step * 0.5, 2)

    def _move_vehicles(self) -> None:
        for vehicle in self.vehicles:
            speed = vehicle["speed"]
            direction = vehicle["direction"]

            if direction == "east":
                vehicle["x"] += speed

                if vehicle["x"] > 100:
                    vehicle["x"] = 0

            elif direction == "west":
                vehicle["x"] -= speed

                if vehicle["x"] < 0:
                    vehicle["x"] = 100

            elif direction == "north":
                vehicle["y"] -= speed

                if vehicle["y"] < 0:
                    vehicle["y"] = 100

            elif direction == "south":
                vehicle["y"] += speed

                if vehicle["y"] > 100:
                    vehicle["y"] = 0

    def _update_metrics(self) -> None:
        self.total_co2 = round(
            467.0 + self.step * 0.18,
            2,
        )

        self.waiting_time = round(
            26.08 + (self.step % 20) * 0.12,
            5,
        )

        self.hotspot_level = round(
            0.004 + (self.step % 30) * 0.0001,
            5,
        )

        self.pollution_risk = round(
            0.000007 + (self.step % 50) * 0.0000001,
            8,
        )

    async def _simulation_loop(self) -> None:
        while self.running:
            await self.step_once()
            await asyncio.sleep(0.5)

    def get_state(self) -> dict[str, Any]:
        return {
            "status": "running" if self.running else "stopped",
            "running": self.running,
            "step": self.step,
            "time": self.time,
            "vehicles": self.vehicles,
            "vehicle_count": len(self.vehicles),
            "moving_vehicles": len(self.vehicles),
            "stopped_vehicles": 0,
            "total_co2": self.total_co2,
            "waiting_time": self.waiting_time,
            "hotspot_level": self.hotspot_level,
            "dispersion_score": self.hotspot_level,
            "pollution_risk": self.pollution_risk,
        }


simulation = Simulation()