import csv
import os

import numpy as np
from ray.rllib.algorithms.ppo import PPOConfig

from rl.ppo_env import EcoTwinEnv


def find_checkpoint():

    checkpoint_folder = (
        "rl/checkpoints"
    )

    if not os.path.exists(
        checkpoint_folder
    ):
        raise FileNotFoundError(
            "Checkpoint folder not found."
        )

    checkpoint_paths = []

    for root, dirs, files in os.walk(
        checkpoint_folder
    ):

        if "algorithm_state.pkl" in files:
            checkpoint_paths.append(
                root
            )

    if not checkpoint_paths:

        raise FileNotFoundError(
            "No RLlib checkpoint found "
            "inside rl/checkpoints."
        )

    checkpoint_paths.sort()

    return checkpoint_paths[-1]


def main():

    print("=" * 60)
    print("EcoTwin PPO Evaluation")
    print("=" * 60)

    checkpoint = find_checkpoint()

    print(
        f"\nLoading checkpoint:\n{checkpoint}"
    )

    # -----------------------------------------------------
    # CREATE ENVIRONMENT
    # -----------------------------------------------------

    def env_creator(config):

        return EcoTwinEnv(
            sumo_config=(
                "sumo/config/ecotwin.sumocfg"
            ),
            use_gui=False
        )

    # -----------------------------------------------------
    # PPO CONFIG
    # -----------------------------------------------------

    config = (
        PPOConfig()
        .environment(
            env=env_creator
        )
        .framework(
            "torch"
        )
        .env_runners(
            num_env_runners=0
        )
    )

    algorithm = (
        config.build()
    )

    # -----------------------------------------------------
    # RESTORE CHECKPOINT
    # -----------------------------------------------------

    algorithm.restore(
        checkpoint
    )

    # -----------------------------------------------------
    # EVALUATION
    # -----------------------------------------------------

    env = EcoTwinEnv(
        sumo_config=(
            "sumo/config/ecotwin.sumocfg"
        ),
        use_gui=False
    )

    observation, info = (
        env.reset()
    )

    rows = []

    total_reward = 0.0

    max_steps = 3600

    for step in range(
        max_steps
    ):

        action = (
            algorithm.compute_single_action(
                observation,
                explore=False
            )
        )

        if isinstance(
            action,
            tuple
        ):
            action = action[0]

        observation, reward, terminated, truncated, info = (
            env.step(action)
        )

        total_reward += reward

        rows.append({
            "step": step,
            "reward": float(reward),
            "vehicle_count": info.get(
                "vehicle_count",
                0
            )
        })

        if terminated or truncated:
            break

    env.close()

    algorithm.stop()

    # -----------------------------------------------------
    # SAVE RESULTS
    # -----------------------------------------------------

    output_file = (
        "sumo/output/"
        "ppo_evaluation_results.csv"
    )

    os.makedirs(
        "sumo/output",
        exist_ok=True
    )

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "step",
                "reward",
                "vehicle_count"
            ]
        )

        writer.writeheader()

        writer.writerows(
            rows
        )

    print(
        f"\nEvaluation results saved to:"
        f"\n{output_file}"
    )

    print(
        f"\nTotal reward: {total_reward}"
    )

    print(
        f"Evaluation steps: {len(rows)}"
    )

    print("\nEvaluation completed.")


if __name__ == "__main__":
    main()