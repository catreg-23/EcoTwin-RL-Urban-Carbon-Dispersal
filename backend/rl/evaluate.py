from __future__ import annotations

from pathlib import Path

from agent import create_agent
from traffic_env import TrafficEnv


def main():
    project_root = Path(__file__).resolve().parent.parent

    sumo_config = (
        project_root
        / "sumo"
        / "config"
        / "ecotwin.sumocfg"
    )

    models_dir = project_root / "models"
    models_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("EcoTwin RL Training")
    print("=" * 60)
    print(f"SUMO configuration: {sumo_config}")
    print(f"Model directory: {models_dir}")

    env = TrafficEnv(
        config_file=str(sumo_config),
        use_gui=False,
        max_steps=1000,
    )

    agent = create_agent(env)

    print("\nStarting PPO training...")

    agent.learn(
        total_timesteps=10_000,
        progress_bar=True,
    )

    model_path = models_dir / "ecotwin_ppo"

    agent.save(str(model_path))

    print("\nTraining completed.")
    print(f"Model saved to: {model_path}")

    env.close()


if __name__ == "__main__":
    main()