import os
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

SUMO_CONFIG = (
    PROJECT_ROOT
    / "sumo"
    / "config"
    / "ecotwin.sumocfg"
)


class SimulationService:

    def __init__(self):

        self.running = False
        self.step_number = 0

        self.traci = None

    def _load_traci(self):

        sumo_home = os.environ.get(
            "SUMO_HOME"
        )

        if sumo_home:

            tools_path = (
                Path(sumo_home)
                / "tools"
            )

            if str(tools_path) not in sys.path:

                sys.path.append(
                    str(tools_path)
                )

        import traci

        self.traci = traci

    def start(self):

        if self.running:
            return {
                "status": "already_running"
            }

        self._load_traci()

        sumo_command = [
            "sumo",
            "-c",
            str(SUMO_CONFIG),
            "--start",
            "--quit-on-end",
        ]

        self.traci.start(
            sumo_command
        )

        self.running = True
        self.step_number = 0

        return {
            "status": "started"
        }

    def step(self):

        if not self.running:

            return {
                "status": "not_running"
            }

        self.traci.simulationStep()

        self.step_number += 1

        return self.get_state()

    def get_state(self):

        if not self.running:

            return {
                "running": False
            }

        vehicle_ids = (
            self.traci.vehicle.getIDList()
        )

        moving = 0
        stopped = 0
        total_waiting = 0.0
        total_co2 = 0.0

        vehicles = []

        for vehicle_id in vehicle_ids:

            speed = (
                self.traci.vehicle.getSpeed(
                    vehicle_id
                )
            )

            waiting = (
                self.traci.vehicle.getAccumulatedWaitingTime(
                    vehicle_id
                )
            )

            co2 = (
                self.traci.vehicle.getCO2Emission(
                    vehicle_id
                )
            )

            position = (
                self.traci.vehicle.getPosition(
                    vehicle_id
                )
            )

            if speed > 0.1:
                moving += 1
            else:
                stopped += 1

            total_waiting += waiting
            total_co2 += co2

            vehicles.append(
                {
                    "id": vehicle_id,
                    "x": position[0],
                    "y": position[1],
                    "speed": speed,
                    "waiting_time": waiting,
                    "co2": co2,
                    "status": (
                        "moving"
                        if speed > 0.1
                        else "stopped"
                    ),
                }
            )

        return {
            "running": True,
            "step": self.step_number,
            "total_vehicles": len(vehicle_ids),
            "moving_vehicles": moving,
            "stopped_vehicles": stopped,
            "total_waiting_time": round(
                total_waiting,
                2
            ),
            "total_co2": round(
                total_co2,
                2
            ),
            "vehicles": vehicles,
        }

    def stop(self):

        if self.running:

            self.traci.close()

            self.running = False

        return {
            "status": "stopped"
        }


simulation_service = SimulationService()