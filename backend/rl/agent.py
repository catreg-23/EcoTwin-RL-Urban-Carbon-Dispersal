from __future__ import annotations

from pathlib import Path

from stable_baselines3 import PPO


def create_agent(env, model_path: str | None = None):
    """Create a PPO reinforcement-learning agent."""

    if model_path:
        path = Path(model_path)

        if path.exists():
            return PPO.load(
                str(path),
                env=env,
            )

    return PPO(
        policy="MlpPolicy",
        env=env,
        learning_rate=3e-4,
        n_steps=512,
        batch_size=64,
        n_epochs=10,
        gamma=0.99,
        gae_lambda=0.95,
        clip_range=0.2,
        ent_coef=0.01,
        verbose=1,
    )