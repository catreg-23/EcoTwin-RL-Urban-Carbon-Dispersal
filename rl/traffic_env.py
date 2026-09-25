from __future__ import annotations

from typing import Any

import gymnasium as gym
import numpy as np
from gymnasium import spaces


class TrafficEnv(gym.Env):
    """
    Basic EcoTwin traffic-control reinforcement learning environment.

    State:
        traffic density
        waiting time
        carbon/CO2 level

    Actions:
        0 = keep current signal phase
        1 = increase signal phase
        2 = decrease signal phase
    """

    metadata = {"render_modes": []}

    def _init_(
        self,
        max_steps: int = 100,
    ) -> None:
        super()._init_()

        self.max_steps = max_steps

        # Three traffic-control actions.
        self.action_space = spaces.Discrete(3)

        # State:
        # [traffic_density, waiting_time, carbon_level]
        #
        # Values are normalized to approximately 0-1.
        self.observation_space = spaces.Box(
            low=np.array([0.0, 0.0, 0.0], dtype=np.float32),
            high=np.array([1.0, 1.0, 1.0], dtype=np.float32),
            dtype=np.float32,
        )

        self.step_count = 0

        self.traffic_density = 0.0
        self.waiting_time = 0.0
        self.carbon_level = 0.0

        self.signal_phase = 0

    def _get_observation(self) -> np.ndarray:
        """
        Return current environment state.
        """

        return np.array(
            [
                self.traffic_density,
                self.waiting_time,
                self.carbon_level,
            ],
            dtype=np.float32,
        )

    def _calculate_reward(self) -> float:
        """
        Reward function.

        Lower traffic, waiting time and carbon emissions
        produce a better reward.
        """

        penalty = (
            0.4 * self.traffic_density
            + 0.35 * self.waiting_time
            + 0.25 * self.carbon_level
        )

        return float(-penalty)

    def reset(
        self,
        *,
        seed: int | None = None,
        options: dict[str, Any] | None = None,
    ):
        """
        Reset the environment.
        """

        super().reset(seed=seed)

        self.step_count = 0
        self.signal_phase = 0

        self.traffic_density = float(
            self.np_random.uniform(0.2, 0.6)
        )

        self.waiting_time = float(
            self.np_random.uniform(0.1, 0.4)
        )

        self.carbon_level = float(
            self.np_random.uniform(0.1, 0.5)
        )

        observation = self._get_observation()

        info = {
            "traffic_density": self.traffic_density,
            "waiting_time": self.waiting_time,
            "carbon_level": self.carbon_level,
            "signal_phase": self.signal_phase,
        }

        return observation, info

    def step(self, action: int):
        """
        Execute one simulation step.
        """

        action = int(action)

        if not self.action_space.contains(action):
            raise ValueError(f"Invalid action: {action}")

        self.step_count += 1

        # Signal-control effect.
        if action == 1:
            self.signal_phase += 1
        elif action == 2:
            self.signal_phase -= 1

        # Keep phase within a reasonable range.
        self.signal_phase = self.signal_phase % 4

        # Small random traffic variation.
        traffic_change = float(
            self.np_random.normal(0.0, 0.04)
        )

        self.traffic_density += traffic_change

        # Signal changes influence traffic.
        if action == 1:
            self.traffic_density -= 0.03
        elif action == 2:
            self.traffic_density += 0.02

        self.traffic_density = float(
            np.clip(self.traffic_density, 0.0, 1.0)
        )

        # Waiting time follows traffic density.
        waiting_change = (
            0.04 * self.traffic_density
            - 0.02
        )

        self.waiting_time += waiting_change

        self.waiting_time = float(
            np.clip(self.waiting_time, 0.0, 1.0)
        )

        # Carbon level follows traffic and waiting.
        carbon_change = (
            0.03 * self.traffic_density
            + 0.02 * self.waiting_time
            - 0.015
        )

        self.carbon_level += carbon_change

        self.carbon_level = float(
            np.clip(self.carbon_level, 0.0, 1.0)
        )

        reward = self._calculate_reward()

        terminated = False

        truncated = self.step_count >= self.max_steps

        observation = self._get_observation()

        info = {
            "traffic_density": self.traffic_density,
            "waiting_time": self.waiting_time,
            "carbon_level": self.carbon_level,
            "signal_phase": self.signal_phase,
            "reward": reward,
        }

        return (
            observation,
            reward,
            terminated,
            truncated,
            info,
        )

    def render(self):
        """
        Display current environment state.
        """

        print(
            f"Step={self.step_count} | "
            f"Density={self.traffic_density:.3f} | "
            f"Waiting={self.waiting_time:.3f} | "
            f"CO2={self.carbon_level:.3f} | "
            f"Phase={self.signal_phase}"
        )