import os
import traci


class SumoEnvironment:
    """
    EcoTwin SUMO environment manager.

    Responsible for:
        - Starting SUMO
        - Connecting through TraCI
        - Advancing simulation
        - Reading vehicle information
        - Reading traffic-light information
        - Closing SUMO
    """

    def __init__(
        self,
        sumo_config="sumo/config/ecotwin.sumocfg",
        use_gui=False,
        step_length=1.0
    ):
        self.sumo_config = sumo_config
        self.use_gui = use_gui
        self.step_length = step_length

        self.running = False
        self.current_step = 0

    # =====================================================
    # START SUMO
    # =====================================================

    def start(self):
        """
        Start SUMO and establish a TraCI connection.
        """

        if self.running:
            print("SUMO is already running.")
            return

        if not os.path.exists(
            self.sumo_config
        ):
            raise FileNotFoundError(
                f"SUMO configuration not found: "
                f"{self.sumo_config}"
            )

        if self.use_gui:
            sumo_binary = "sumo-gui"
        else:
            sumo_binary = "sumo"

        command = [
            sumo_binary,
            "-c",
            self.sumo_config,
            "--step-length",
            str(self.step_length)
        ]

        print("Starting SUMO...")

        traci.start(command)

        self.running = True
        self.current_step = 0

        print("SUMO started successfully.")

    # =====================================================
    # STEP
    # =====================================================

    def step(self):
        """
        Advance SUMO by one simulation step.
        """

        if not self.running:
            raise RuntimeError(
                "SUMO is not running. "
                "Call start() first."
            )

        traci.simulationStep()

        self.current_step += 1

        return self.get_state()

    # =====================================================
    # VEHICLE INFORMATION
    # =====================================================

    def get_vehicles(self):
        """
        Get information about all vehicles.
        """

        if not self.running:
            return []

        vehicle_ids = (
            traci.vehicle.getIDList()
        )

        vehicles = []

        for vehicle_id in vehicle_ids:

            x, y = (
                traci.vehicle.getPosition(
                    vehicle_id
                )
            )

            speed = (
                traci.vehicle.getSpeed(
                    vehicle_id
                )
            )

            co2 = (
                traci.vehicle.getCO2Emission(
                    vehicle_id
                )
            )

            waiting_time = (
                traci.vehicle.getAccumulatedWaitingTime(
                    vehicle_id
                )
            )

            vehicles.append({
                "id": vehicle_id,
                "x": float(x),
                "y": float(y),
                "speed": float(speed),
                "co2": float(co2),
                "waiting_time": float(
                    waiting_time
                )
            })

        return vehicles

    # =====================================================
    # TRAFFIC LIGHT INFORMATION
    # =====================================================

    def get_traffic_lights(self):
        """
        Get current traffic-light information.
        """

        if not self.running:
            return []

        traffic_light_ids = (
            traci.trafficlight.getIDList()
        )

        traffic_lights = []

        for tls_id in traffic_light_ids:

            phase = (
                traci.trafficlight.getPhase(
                    tls_id
                )
            )

            state = (
                traci.trafficlight.getRedYellowGreenState(
                    tls_id
                )
            )

            next_switch = (
                traci.trafficlight.getNextSwitch(
                    tls_id
                )
            )

            current_time = (
                traci.simulation.getTime()
            )

            remaining = (
                next_switch - current_time
            )

            traffic_lights.append({
                "id": tls_id,
                "phase": int(phase),
                "state": state,
                "remaining": max(
                    0.0,
                    float(remaining)
                )
            })

        return traffic_lights

    # =====================================================
    # SIMULATION STATE
    # =====================================================

    def get_state(self):
        """
        Return complete current SUMO state.
        """

        if not self.running:
            return {
                "running": False,
                "step": self.current_step,
                "vehicles": [],
                "traffic_lights": []
            }

        vehicles = self.get_vehicles()

        traffic_lights = (
            self.get_traffic_lights()
        )

        total_co2 = sum(
            vehicle["co2"]
            for vehicle in vehicles
        )

        total_waiting_time = sum(
            vehicle["waiting_time"]
            for vehicle in vehicles
        )

        return {
            "running": True,

            "step": self.current_step,

            "simulation_time": float(
                traci.simulation.getTime()
            ),

            "vehicle_count": len(
                vehicles
            ),

            "total_co2": float(
                total_co2
            ),

            "total_waiting_time": float(
                total_waiting_time
            ),

            "vehicles": vehicles,

            "traffic_lights": traffic_lights
        }

    # =====================================================
    # CHECK SIMULATION
    # =====================================================

    def is_finished(self):
        """
        Check whether SUMO has finished.
        """

        if not self.running:
            return True

        return (
            traci.simulation.getMinExpectedNumber()
            <= 0
        )

    # =====================================================
    # CLOSE SUMO
    # =====================================================

    def close(self):
        """
        Close the TraCI connection.
        """

        if not self.running:
            return

        try:
            traci.close()
        except Exception:
            pass

        self.running = False

        print("SUMO connection closed.")

    # =====================================================
    # RESET
    # =====================================================

    def reset(self):
        """
        Restart SUMO simulation.
        """

        self.close()

        self.current_step = 0

        self.start()

        return self.get_state()


# =========================================================
# SIMPLE TEST
# =========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("EcoTwin SUMO Environment Test")
    print("=" * 60)

    env = SumoEnvironment(
        sumo_config=(
            "sumo/config/ecotwin.sumocfg"
        ),
        use_gui=False
    )

    try:

        env.start()

        print("\nSUMO started.")

        for _ in range(5):

            state = env.step()

            print(
                f"\nStep: {state['step']}"
            )

            print(
                f"Vehicles: "
                f"{state['vehicle_count']}"
            )

            print(
                f"CO2: "
                f"{state['total_co2']}"
            )

            print(
                f"Waiting time: "
                f"{state['total_waiting_time']}"
            )

            if env.is_finished():
                break

    except Exception as error:

        print(
            f"\nSUMO test failed:"
        )

        print(error)

    finally:

        env.close()

    print("\nTest completed.")