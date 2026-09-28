import asyncio
import random
from typing import Dict, List


class Simulation:
    def _init_(self):
        self.running = False
        self.step = 0
        self.time = 0

        self.vehicle_count = 59
        self.moving_vehicles = 42
        self.stopped_vehicles = 17

        self.total_co2 = 467.59
        self.waiting_time = 2562247
        self.dispersion_score = 0.584
        self.pollution_peak = 90895.37

        self.co2_history: List[float] = []
        self.waiting_history: List[float] = []
        self.time_history: List[int] = []

        self.max_history = 30

        self._task = None

    def get_state(self) -> Dict:
        return {
            "status": "running" if self.running else "stopped",
            "running": self.running,
            "step": self.step,
            "time": self.time,

            "vehicles": self.vehicle_count,
            "vehicle_count": self.vehicle_count,
            "moving_vehicles": self.moving_vehicles,
            "stopped_vehicles": self.stopped_vehicles,

            "total_co2": round(self.total_co2, 2),
            "waiting_time": round(self.waiting_time, 2),
            "hotspot_level": round(self.dispersion_score, 3),
            "dispersion_score": round(self.dispersion_score, 3),
            "pollution_peak": round(self.pollution_peak, 2),

            "co2_history": self.co2_history,
            "waiting_history": self.waiting_history,
            "time_history": self.time_history,
        }

    async def update_loop(self):
        while self.running:
            self.step += 1
            self.time += 1

            # Demo live simulation values.
            # Later this can be replaced by actual SUMO values.
            self.vehicle_count = max(
                20,
                59 + random.randint(-3, 3)
            )

            self.moving_vehicles = max(
                0,
                min(
                    self.vehicle_count,
                    self.vehicle_count - random.randint(10, 20)
                )
            )

            self.stopped_vehicles = (
                self.vehicle_count - self.moving_vehicles
            )

            self.total_co2 += random.uniform(-1.5, 2.5)

            self.waiting_time += random.uniform(
                -5000,
                12000
            )

            self.dispersion_score = max(
                0.1,
                min(
                    1.0,
                    self.dispersion_score
                    + random.uniform(-0.02, 0.02)
                )
            )

            self.pollution_peak = max(
                1000,
                self.pollution_peak
                + random.uniform(-500, 700)
            )

            self.co2_history.append(self.total_co2)
            self.waiting_history.append(self.waiting_time)
            self.time_history.append(self.time)

            if len(self.co2_history) > self.max_history:
                self.co2_history.pop(0)

            if len(self.waiting_history) > self.max_history:
                self.waiting_history.pop(0)

            if len(self.time_history) > self.max_history:
                self.time_history.pop(0)

            await asyncio.sleep(1)

    async def start(self):
        if self.running:
            return

        self.running = True

        self._task = asyncio.create_task(
            self.update_loop()
        )

    async def stop(self):
        self.running = False

        if self._task:
            self._task.cancel()
            self._task = None

    async def reset(self):
        await self.stop()

        self.step = 0
        self.time = 0

        self.vehicle_count = 59
        self.moving_vehicles = 42
        self.stopped_vehicles = 17

        self.total_co2 = 467.59
        self.waiting_time = 2562247
        self.dispersion_score = 0.584
        self.pollution_peak = 90895.37

        self.co2_history = []
        self.waiting_history = []
        self.time_history = []