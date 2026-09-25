from __future__ import annotations

from pathlib import Path
from typing import Any

import gymnasium as gym
import numpy as np
import traci
from gymnasium import spaces


class EcoTwinEnv(gym.Env):
    """
    SUMO environment for the EcoTwin RL Urban Carbon Dispersal project.

    The environment:
    - Starts SUMO
    - Reads traffic-light information
    - Applies traffic-light actions
    - Measures waiting time
    - Measures CO2 emissions
    - Calculates a reward
    """

    metadata = {"render_modes": ["human"]}

    def _init_(
        self,
        sumo_cfg: str | None = None,
        use_gui: bool = False,
        max_steps: int = 1000,
        w_wait: float = 1.0,
        w_hotspot: float = 1.0,
        w_total_co2: float = 1.0,
    ) -> None:

        super()._init_()

        # ---------------------------------------------------------
        # Project paths
        # ---------------------------------------------------------

        project_root = Path(__file__).resolve().parents[2]

        if sumo_cfg is None:
            sumo_cfg = (
                project_root
                / "sumo"
                / "config"
                / "ecotwin.sumocfg"
            )

        self.sumo_cfg = Path(sumo_cfg).resolve()

        # ---------------------------------------------------------
        # Configuration
        # ---------------------------------------------------------

        self.use_gui = use_gui
        self.max_steps = max_steps

        self.w_wait = float(w_wait)
        self.w_hotspot = float(w_hotspot)
        self.w_total_co2 = float(w_total_co2)

        self.step_count = 0

        self.sumo_started = False

        # Traffic-light information
        self.traffic_lights: list[str] = []

        self.n_lights = 1
        self.n_phases_per_light = 2

        # ---------------------------------------------------------
        # Action space
        #
        # One action for each traffic light.
        # ---------------------------------------------------------

        self.action_space = spaces.MultiDiscrete(
            np.array([self.n_phases_per_light] * self.n_lights)
        )

        # ---------------------------------------------------------
        # Observation:
        #
        # 0 = mean waiting time
        # 1 = total CO2
        # 2 = number of vehicles
        # 3 = hotspot level
        # ---------------------------------------------------------

        self.observation_space = spaces.Box(
            low=np.array(
                [
                    0.0,
                    0.0,
                    0.0,
                    0.0,
                ],
                dtype=np.float32,
            ),
            high=np.array(
                [
                    np.inf,
                    np.inf,
                    np.inf,
                    np.inf,
                ],
                dtype=np.float32,
            ),
            dtype=np.float32,
        )

    # =============================================================
    # SUMO START
    # =============================================================

    def _start_sumo(self) -> None:
        """Start a new SUMO process."""

        if self.sumo_started:
            return

        if not self.sumo_cfg.exists():
            raise FileNotFoundError(
                f"SUMO configuration file not found:\n"
                f"{self.sumo_cfg}"
            )

        sumo_binary = "sumo-gui" if self.use_gui else "sumo"

        command = [
            sumo_binary,
            "-c",
            str(self.sumo_cfg),
            "--start",
            "--quit-on-end",
        ]

        traci.start(command)

        self.sumo_started = True

        # Get traffic-light IDs from SUMO
        self.traffic_lights = list(
            traci.trafficlight.getIDList()
        )

        # ---------------------------------------------------------
        # If traffic lights exist
        # ---------------------------------------------------------

        if self.traffic_lights:

            self.n_lights = len(self.traffic_lights)

            phase_counts = []

            for tls_id in self.traffic_lights:
                try:
                    logic = traci.trafficlight.getAllProgramLogics(
                        tls_id
                    )

                    if logic:
                        phases = logic[0].phases

                        if phases:
                            phase_counts.append(len(phases))

                except Exception:
                    pass

            if phase_counts:
                self.n_phases_per_light = max(
                    1,
                    min(phase_counts),
                )
            else:
                self.n_phases_per_light = 2

        else:
            # No traffic lights in the SUMO network.
            #
            # Keep one dummy action so RL code can still run.
            self.n_lights = 1
            self.n_phases_per_light = 2

        # Rebuild action space after discovering SUMO lights.

        self.action_space = spaces.MultiDiscrete(
            np.array(
                [self.n_phases_per_light] * self.n_lights,
                dtype=np.int64,
            )
        )

    # =============================================================
    # APPLY ACTION
    # =============================================================

    def _apply_action(self, action: Any) -> None:
        """Apply RL actions to SUMO traffic lights."""

        if not self.sumo_started:
            return

        if not self.traffic_lights:
            return

        action_array = np.asarray(action).flatten()

        for index, tls_id in enumerate(self.traffic_lights):

            if index >= len(action_array):
                break

            phase = int(action_array[index])

            try:

                logic = traci.trafficlight.getAllProgramLogics(
                    tls_id
                )

                if not logic:
                    continue

                phases = logic[0].phases

                if not phases:
                    continue

                phase = phase % len(phases)

                traci.trafficlight.setPhase(
                    tls_id,
                    phase,
                )

            except Exception:
                # Continue simulation even if one traffic light
                # cannot accept the requested phase.
                continue

    # =============================================================
    # GET METRICS
    # =============================================================

    def _get_metrics(self) -> dict[str, float]:
        """Read traffic and CO2 metrics from SUMO."""

        if not self.sumo_started:
            return {
                "mean_wait_time": 0.0,
                "total_co2": 0.0,
                "vehicles": 0.0,
                "hotspot_level": 0.0,
            }

        try:
            vehicle_ids = traci.vehicle.getIDList()
        except Exception:
            vehicle_ids = []

        total_waiting = 0.0
        total_co2 = 0.0
        stopped_vehicles = 0

        for vehicle_id in vehicle_ids:

            try:
                waiting_time = float(
                    traci.vehicle.getAccumulatedWaitingTime(
                        vehicle_id
                    )
                )

                co2 = float(
                    traci.vehicle.getCO2Emission(
                        vehicle_id
                    )
                )

                speed = float(
                    traci.vehicle.getSpeed(
                        vehicle_id
                    )
                )

                total_waiting += waiting_time
                total_co2 += max(0.0, co2)

                if speed < 0.1:
                    stopped_vehicles += 1

            except Exception:
                continue

        vehicle_count = len(vehicle_ids)

        if vehicle_count > 0:
            mean_wait_time = (
                total_waiting / vehicle_count
            )
        else:
            mean_wait_time = 0.0

        # Simple hotspot indicator.
        #
        # More stopped vehicles = higher hotspot level.

        if vehicle_count > 0:
            hotspot_level = (
                stopped_vehicles / vehicle_count
            )
        else:
            hotspot_level = 0.0

        return {
            "mean_wait_time": float(mean_wait_time),
            "total_co2": float(total_co2),
            "vehicles": float(vehicle_count),
            "hotspot_level": float(hotspot_level),
        }

    # =============================================================
    # OBSERVATION
    # =============================================================

    def _get_observation(
        self,
        metrics: dict[str, float],
    ) -> np.ndarray:

        return np.array(
            [
                metrics["mean_wait_time"],
                metrics["total_co2"],
                metrics["vehicles"],
                metrics["hotspot_level"],
            ],
            dtype=np.float32,
        )

    # =============================================================
    # REWARD
    # =============================================================

    def _calculate_reward(
        self,
        metrics: dict[str, float],
    ) -> float:

        reward = (
            -self.w_wait
            * metrics["mean_wait_time"]
            -self.w_hotspot
            * metrics["hotspot_level"]
            -self.w_total_co2
            * (metrics["total_co2"] / 1000.0)
        )

        return float(reward)

    # =============================================================
    # RESET
    # =============================================================

    def reset(
        self,
        *,
        seed: int | None = None,
        options: dict[str, Any] | None = None,
    ):

        super().reset(seed=seed)

        # Close previous SUMO connection.

        self.close()

        self.step_count = 0
        self.sumo_started = False
        self.traffic_lights = []

        # Start SUMO.

        self._start_sumo()

        # Get initial metrics.

        metrics = self._get_metrics()

        observation = self._get_observation(
            metrics
        )

        info = {
            "mean_wait_time": metrics["mean_wait_time"],
            "total_co2": metrics["total_co2"],
            "vehicles": metrics["vehicles"],
            "hotspot_level": metrics["hotspot_level"],
        }

        return observation, info

    # =============================================================
    # STEP
    # =============================================================

    def step(self, action):

        if not self.sumo_started:
            raise RuntimeError(
                "SUMO is not running. Call env.reset() first."
            )

        # Apply traffic-light action.

        self._apply_action(action)

        # Advance SUMO by one second.

        traci.simulationStep()

        self.step_count += 1

        # Read metrics.

        metrics = self._get_metrics()

        # Build observation.

        observation = self._get_observation(
            metrics
        )

        # Calculate reward.

        reward = self._calculate_reward(
            metrics
        )

        # Check termination.

        simulation_finished = False

        try:
            simulation_finished = (
                traci.simulation.getMinExpectedNumber()
                <= 0
            )
        except Exception:
            simulation_finished = False

        terminated = bool(
            simulation_finished
        )

        truncated = bool(
            self.step_count >= self.max_steps
        )

        info = {
            "step": self.step_count,
            "mean_wait_time": metrics[
                "mean_wait_time"
            ],
            "total_co2": metrics[
                "total_co2"
            ],
            "vehicles": metrics[
                "vehicles"
            ],
            "hotspot_level": metrics[
                "hotspot_level"
            ],
        }

        return (
            observation,
            reward,
            terminated,
            truncated,
            info,
        )

    # =============================================================
    # CLOSE
    # =============================================================

    def close(self) -> None:

        if self.sumo_started:

            try:
                traci.close()
            except Exception:
                pass

        self.sumo_started = False