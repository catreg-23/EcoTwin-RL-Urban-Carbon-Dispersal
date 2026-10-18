import os
import sys
from pathlib import Path

import numpy as np
import gymnasium as gym
from gymnasium import spaces


# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SUMO_CONFIG = (
    PROJECT_ROOT
    / "sumo"
    / "config"
    / "ecotwin.sumocfg"
)


# ============================================================
# ECOTWIN PPO ENVIRONMENT
# ============================================================

class EcoTwinEnv(gym.Env):

    metadata = {
        "render_modes": []
    }

    def __init__(
        self,
        max_steps=1000,
        use_gui=False
    ):

        super().__init__()

        self.max_steps = max_steps
        self.use_gui = use_gui

        self.step_count = 0

        self.traci = None

        # ----------------------------------------------------
        # Traffic-light IDs will be detected from SUMO
        # ----------------------------------------------------

        self.tls_ids = []

        # ----------------------------------------------------
        # Action:
        #
        # 0 = keep current phase
        # 1 = change phase
        # ----------------------------------------------------

        self.action_space = spaces.Discrete(2)

        # ----------------------------------------------------
        # Observation:
        #
        # 4 traffic measurements
        # + current phase
        #
        # [queue,
        #  vehicle_count,
        #  waiting_time,
        #  co2,
        #  phase]
        # ----------------------------------------------------

        self.observation_space = spaces.Box(
            low=np.array(
                [
                    0.0,
                    0.0,
                    0.0,
                    0.0,
                    0.0
                ],
                dtype=np.float32
            ),
            high=np.array(
                [
                    np.inf,
                    np.inf,
                    np.inf,
                    np.inf,
                    100.0
                ],
                dtype=np.float32
            ),
            dtype=np.float32
        )

    # ========================================================
    # SUMO / TRACI SETUP
    # ========================================================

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

    # ========================================================
    # START SUMO
    # ========================================================

    def _start_sumo(self):

        self._load_traci()

        if self.use_gui:

            sumo_binary = "sumo-gui"

        else:

            sumo_binary = "sumo"

        command = [
            sumo_binary,
            "-c",
            str(SUMO_CONFIG),

            "--start",

            "--quit-on-end",

            "--no-step-log",

            "--no-warnings",
        ]

        self.traci.start(
            command
        )

        # Get traffic-light IDs
        self.tls_ids = (
            self.traci.trafficlight.getIDList()
        )

    # ========================================================
    # RESET
    # ========================================================

    def reset(
        self,
        *,
        seed=None,
        options=None
    ):

        super().reset(
            seed=seed
        )

        # Close previous SUMO
        if self.traci is not None:

            try:

                self.traci.close()

            except Exception:

                pass

        self.step_count = 0

        self._start_sumo()

        # Advance simulation once
        self.traci.simulationStep()

        observation = (
            self._get_observation()
        )

        info = {
            "traffic_lights": self.tls_ids
        }

        return observation, info

    # ========================================================
    # OBSERVATION
    # ========================================================

    def _get_observation(self):

        vehicle_ids = (
            self.traci.vehicle.getIDList()
        )

        total_vehicles = len(
            vehicle_ids
        )

        total_waiting = 0.0

        total_co2 = 0.0

        queue_length = 0

        # ----------------------------------------------------
        # Vehicle information
        # ----------------------------------------------------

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

            total_waiting += waiting

            total_co2 += co2

            # Vehicle considered stopped
            # when speed < 0.1 m/s
            if speed < 0.1:

                queue_length += 1

        # ----------------------------------------------------
        # Traffic-light phase
        # ----------------------------------------------------

        current_phase = 0

        if self.tls_ids:

            current_phase = (
                self.traci.trafficlight.getPhase(
                    self.tls_ids[0]
                )
            )

        observation = np.array(
            [
                queue_length,
                total_vehicles,
                total_waiting,
                total_co2,
                current_phase
            ],
            dtype=np.float32
        )

        return observation

    # ========================================================
    # ACTION
    # ========================================================

    def _apply_action(
        self,
        action
    ):

        if not self.tls_ids:

            return

        tls_id = self.tls_ids[0]

        current_phase = (
            self.traci.trafficlight.getPhase(
                tls_id
            )
        )

        # ----------------------------------------------------
        # Action 0
        # Keep current phase
        # ----------------------------------------------------

        if action == 0:

            return

        # ----------------------------------------------------
        # Action 1
        # Change phase
        # ----------------------------------------------------

        if action == 1:

            logic = (
                self.traci.trafficlight.getAllProgramLogics(
                    tls_id
                )
            )

            if not logic:

                return

            phases = (
                logic[0].phases
            )

            if len(phases) <= 1:

                return

            next_phase = (
                (current_phase + 1)
                % len(phases)
            )

            self.traci.trafficlight.setPhase(
                tls_id,
                next_phase
            )

    # ========================================================
    # REWARD
    # ========================================================

    def _calculate_reward(
        self,
        observation
    ):

        queue_length = observation[0]

        waiting_time = observation[2]

        co2 = observation[3]

        # ----------------------------------------------------
        # Reward:
        #
        # Less queue
        # Less waiting
        # Less CO2
        #
        # = Better reward
        # ----------------------------------------------------

        reward = (
            -1.0 * queue_length
            -0.05 * waiting_time
            -0.001 * co2
        )

        return float(reward)

    # ========================================================
    # STEP
    # ========================================================

    def step(
        self,
        action
    ):

        # Apply PPO action
        self._apply_action(
            int(action)
        )

        # Run SUMO
        self.traci.simulationStep()

        self.step_count += 1

        # Get new observation
        observation = (
            self._get_observation()
        )

        # Calculate reward
        reward = (
            self._calculate_reward(
                observation
            )
        )

        # ----------------------------------------------------
        # Check termination
        # ----------------------------------------------------

        simulation_end = (
            self.traci.simulation.getMinExpectedNumber()
            <= 0
        )

        terminated = (
            simulation_end
        )

        truncated = (
            self.step_count
            >= self.max_steps
        )

        info = {
            "queue_length": float(
                observation[0]
            ),

            "vehicle_count": float(
                observation[1]
            ),

            "waiting_time": float(
                observation[2]
            ),

            "co2": float(
                observation[3]
            ),

            "phase": int(
                observation[4]
            )
        }

        return (
            observation,
            reward,
            terminated,
            truncated,
            info
        )

    # ========================================================
    # CLOSE
    # ========================================================

    def close(self):

        if self.traci is not None:

            try:

                self.traci.close()

            except Exception:

                pass

            self.traci = None