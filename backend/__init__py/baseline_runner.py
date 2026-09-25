from __future__ import annotations

import argparse
import statistics

from backend.environment.sumo_environment import EcoTwinEnv
from backend.rl.config import env_config


def run_episode(env: EcoTwinEnv, policy_fn, max_steps: int) -> dict:
    obs, _ = env.reset()

    total_wait = []
    total_hotspot = []
    total_co2 = []
    total_reward = 0.0

    for step in range(max_steps):
        action = policy_fn(env, obs, step)

        obs, reward, terminated, truncated, info = env.step(action)

        total_reward += reward
        total_wait.append(info["mean_wait_time"])
        total_hotspot.append(info["hotspot_penalty"])
        total_co2.append(info["total_co2"])

        if terminated or truncated:
            break

    return {
        "total_reward": total_reward,
        "avg_wait_time": (
            statistics.mean(total_wait) if total_wait else 0.0
        ),
        "avg_hotspot_penalty": (
            statistics.mean(total_hotspot)
            if total_hotspot
            else 0.0
        ),
        "final_total_co2": (
            total_co2[-1] if total_co2 else 0.0
        ),
    }


def static_policy(env, obs, step):
    """Baseline: traffic lights never change phase."""
    return [0] * env.n_lights


def cycling_policy(env, obs, step):
    """Baseline: naive round-robin phase rotation."""
    return [
        (step + i) % env.n_phases_per_light
        for i in range(env.n_lights)
    ]


def make_trained_policy_fn(checkpoint_path: str):
    """Load an RLlib PPO checkpoint."""

    from ray.rllib.algorithms.algorithm import Algorithm

    algo = Algorithm.from_checkpoint(checkpoint_path)

    def policy_fn(env, obs, step):
        return algo.compute_single_action(obs)

    return policy_fn


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--checkpoint",
        type=str,
        default=None,
        help=(
            "Path to an RLlib checkpoint directory. "
            "If omitted, only baseline policies run."
        ),
    )

    parser.add_argument(
        "--episodes",
        type=int,
        default=3,
    )

    parser.add_argument(
        "--max-steps",
        type=int,
        default=500,
    )

    args = parser.parse_args()

    policies = {
        "static (never switch)": static_policy,
        "round-robin cycling": cycling_policy,
    }

    if args.checkpoint:
        policies["trained PPO agent"] = (
            make_trained_policy_fn(args.checkpoint)
        )

    print(
        f"{'Policy':<28} "
        f"{'Avg Reward':>12} "
        f"{'Avg Wait(s)':>12} "
        f"{'Avg Hotspot':>14} "
        f"{'Final CO2':>12}"
    )

    print("-" * 82)

    for name, policy_fn in policies.items():

        env = EcoTwinEnv(
            sumocfg_path=env_config.sumocfg_path,
            max_steps=args.max_steps,
            w_wait=env_config.w_wait,
            w_hotspot=env_config.w_hotspot,
            w_total_co2=env_config.w_total_co2,
        )

        episode_results = [
            run_episode(
                env,
                policy_fn,
                args.max_steps,
            )
            for _ in range(args.episodes)
        ]

        env.close()

        avg_reward = statistics.mean(
            r["total_reward"]
            for r in episode_results
        )

        avg_wait = statistics.mean(
            r["avg_wait_time"]
            for r in episode_results
        )

        avg_hotspot = statistics.mean(
            r["avg_hotspot_penalty"]
            for r in episode_results
        )

        avg_co2 = statistics.mean(
            r["final_total_co2"]
            for r in episode_results
        )

        print(
            f"{name:<28} "
            f"{avg_reward:>12.2f} "
            f"{avg_wait:>12.2f} "
            f"{avg_hotspot:>14.2f} "
            f"{avg_co2:>12.1f}"
        )


if __name__ == "__main__":
    main()