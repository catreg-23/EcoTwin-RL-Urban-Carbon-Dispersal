from __future__ import annotations

import os
import shutil
from pathlib import Path

import gymnasium as gym
import numpy as np
import traci
from gymnasium import spaces


class SumoEnv(gym.Env):
    """SUMO environment for traffic-signal reinforcement learning."""

    metadata = {"render_modes": []}

    def _init_(
        self,
        config_file: str | None = None,
        use_gui: bool = False,
        max_steps: int = 1000,
    ):
        super()._init_()

        self.project_root = Path(__file__).resolve().parent.parent

        self.config_file = Path(
            config_file
            or self.project_root / "sumo" / "config" / "ecotwin.sumocfg"
        ).resolve()

        self.use_gui = use_gui
        self.max_steps = max_steps
        self.step_count = 0

        self.tls_id: str | None = None
        self.num_phases = 2

        # Observation:
        # 0 = number of vehicles
        # 1 = total waiting time
        # 2 = total CO2 emission in kg
        # 3 = average speed
        # 4 = traffic-light phase
        self.observation_space = spaces.Box(
            low=np.array([0.0, 0.0, 0.0, 0.0, 0.0], dtype=np.float32),
            high=np.array(
                [np.inf, np.inf, np.inf, np.inf, 1.0],
                dtype=np.float32,
            ),
            dtype=np.float32,
        )

        # 0 = keep current phase
        # 1 = change to next phase
        self.action_space = spaces.Discrete(2)

    def _find_sumo_binary(self) -> str:
        """Find SUMO executable."""
        if self.use_gui:
            binary = shutil.which("sumo-gui")
            if binary:
                return binary
            return "sumo-gui"

        binary = shutil.which("sumo")
        if binary:
            return binary

        return "sumo"

    def _start_sumo(self) -> None:
        """Start a new SUMO/TraCI session."""
        if not self.config_file.exists():
            raise FileNotFoundError(
                f"SUMO configuration file not found:\n{self.config_file}"
            )

        if traci.isLoaded():
            traci.close()

        sumo_binary = self._find_sumo_binary()

        command = [
            sumo_binary,
            "-c",
            str(self.config_file),
            "--start",
            "--quit-on-end",
        ]

        traci.start(command)

        traffic_lights = traci.trafficlight.getIDList()

        if not traffic_lights:
            raise RuntimeError(
                "No traffic lights were found in the SUMO network."
            )

        self.tls_id = traffic_lights[0]

        logic = traci.trafficlight.getAllProgramLogics(self.tls_id)

        if logic and logic[0].phases:
            self.num_phases = max(1, len(logic[0].phases))
        else:
            self.num_phases = 2

    def _get_observation(self) -> np.ndarray:
        """Collect traffic state from SUMO."""
        vehicle_ids = traci.vehicle.getIDList()

        vehicle_count = len(vehicle_ids)
        total_waiting = 0.0
        total_co2_mg = 0.0
        total_speed = 0.0

        for vehicle_id in vehicle_ids:
            try:
                total_waiting += traci.vehicle.getWaitingTime(vehicle_id)
                total_co2_mg += traci.vehicle.getCO2Emission(vehicle_id)
                total_speed += traci.vehicle.getSpeed(vehicle_id)
            except traci.TraCIException:
                continue

        if vehicle_count > 0:
            average_speed = total_speed / vehicle_count
        else:
            average_speed = 0.0

        phase = 0

        if self.tls_id is not None:
            try:
                phase = traci.trafficlight.getPhase(self.tls_id)
            except traci.TraCIException:
                phase = 0

        phase_normalized = (
            phase / max(1, self.num_phases - 1)
            if self.num_phases > 1
            else 0.0
        )

        return np.array(
            [
                vehicle_count,
                total_waiting,
                total_co2_mg / 1_000_000.0,
                average_speed,
                phase_normalized,
            ],
            dtype=np.float32,
        )

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)

        self.step_count = 0

        self._start_sumo()

        observation = self._get_observation()

        info = {
            "step": self.step_count,
            "traffic_light": self.tls_id,
        }

        return observation, info

    def step(self, action):
        if self.tls_id is None:
            raise RuntimeError("SUMO environment has not been initialized.")

        action = int(action)

        current_phase = traci.trafficlight.getPhase(self.tls_id)

        if action == 1:
            next_phase = (current_phase + 1) % self.num_phases

            traci.trafficlight.setPhase(
                self.tls_id,
                next_phase,
            )

        # Advance SUMO by one simulation step.
        traci.simulationStep()

        self.step_count += 1

        observation = self._get_observation()

        waiting_time = float(observation[1])
        co2_kg = float(observation[2])

        # Reward:
        # Lower waiting time and lower CO2 give a better reward.
        reward = -(
            0.01 * waiting_time
            + 0.10 * co2_kg
        )

        simulation_finished = (
            traci.simulation.getMinExpectedNumber() <= 0
        )

        terminated = simulation_finished
        truncated = self.step_count >= self.max_steps

        info = {
            "step": self.step_count,
            "vehicle_count": int(observation[0]),
            "waiting_time": waiting_time,
            "co2_kg": co2_kg,
            "average_speed": float(observation[3]),
            "traffic_light": self.tls_id,
            "phase": int(traci.trafficlight.getPhase(self.tls_id)),
        }

        if terminated or truncated:
            self.close()

        return observation, reward, terminated, truncated, info

    def close(self):
        """Close SUMO connection."""
        if traci.isLoaded():
            try:
                traci.close()
            except traci.TraCIException:
                pass