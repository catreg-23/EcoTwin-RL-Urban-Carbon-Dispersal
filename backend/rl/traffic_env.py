from __future__ import annotations

import gymnasium as gym

from .sumo_env import SumoEnv


class TrafficEnv(gym.Wrapper):
    """EcoTwin traffic environment."""

    def _init_(
        self,
        config_file: str | None = None,
        use_gui: bool = False,
        max_steps: int = 1000,
    ):
        env = SumoEnv(
            config_file=config_file,
            use_gui=use_gui,
            max_steps=max_steps,
        )

        super()._init_(env)

    def reset(self, **kwargs):
        return self.env.reset(**kwargs)

    def step(self, action):
        return self.env.step(action)

    def close(self):
        self.env.close()