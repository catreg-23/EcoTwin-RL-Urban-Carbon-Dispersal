from __future__ import annotations

import argparse
import statistics
from typing import Any

from rl.traffic_env import TrafficEnv


def run_episode(env: TrafficEnv, max_steps: int) -> dict[str, float]:
    """Run one evaluation episode using a simple fixed policy."""

    reset_result = env.reset()

    if isinstance(reset_result, tuple):
        observation = reset_result[0]
    else:
        observation = reset_result

    total_reward = 0.0
    rewards: list[float] = []

    for _ in range(max_steps):
        # Keep the current traffic-light phase.
        action = 0

        result = env.step(action)

        if len(result) == 5:
            observation, reward, terminated, truncated, info = result
            done = bool(terminated or truncated)
        elif len(result) == 4:
            observation, reward, done, info = result
            done = bool(done)
        else:
            raise RuntimeError(
                "Environment step() must return 4 or 5 values."
            )

        reward = float(reward)
        rewards.append(reward)
        total_reward += reward

        if done:
            break

    return {
        "total_reward": total_reward,
        "mean_reward": (
            statistics.mean(rewards) if rewards else 0.0
        ),
        "steps": float(len(rewards)),
    }


def evaluate(
    episodes: int = 5,
    max_steps: int = 1000,
) -> dict[str, Any]:
    """Evaluate the traffic environment."""

    if episodes <= 0:
        raise ValueError("episodes must be greater than 0")

    if max_steps <= 0:
        raise ValueError("max_steps must be greater than 0")

    env = TrafficEnv()

    results: list[dict[str, float]] = []

    try:
        for episode in range(1, episodes + 1):
            result = run_episode(env, max_steps)
            results.append(result)

            print(
                f"Episode {episode}: "
                f"reward={result['total_reward']:.3f}, "
                f"mean_reward={result['mean_reward']:.3f}, "
                f"steps={int(result['steps'])}"
            )

    finally:
        close_method = getattr(env, "close", None)

        if callable(close_method):
            close_method()

    total_rewards = [
        item["total_reward"] for item in results
    ]

    mean_rewards = [
        item["mean_reward"] for item in results
    ]

    return {
        "episodes": episodes,
        "mean_total_reward": (
            statistics.mean(total_rewards)
            if total_rewards
            else 0.0
        ),
        "mean_step_reward": (
            statistics.mean(mean_rewards)
            if mean_rewards
            else 0.0
        ),
        "best_total_reward": (
            max(total_rewards)
            if total_rewards
            else 0.0
        ),
        "worst_total_reward": (
            min(total_rewards)
            if total_rewards
            else 0.0
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Evaluate the EcoTwin traffic-control environment."
    )

    parser.add_argument(
        "--episodes",
        type=int,
        default=5,
        help="Number of evaluation episodes.",
    )

    parser.add_argument(
        "--max-steps",
        type=int,
        default=1000,
        help="Maximum steps per episode.",
    )

    args = parser.parse_args()

    summary = evaluate(
        episodes=args.episodes,
        max_steps=args.max_steps,
    )

    print("\nEvaluation Summary")
    print("------------------")
    print(f"Episodes: {summary['episodes']}")
    print(
        f"Mean total reward: "
        f"{summary['mean_total_reward']:.3f}"
    )
    print(
        f"Mean step reward: "
        f"{summary['mean_step_reward']:.3f}"
    )
    print(
        f"Best total reward: "
        f"{summary['best_total_reward']:.3f}"
    )
    print(
        f"Worst total reward: "
        f"{summary['worst_total_reward']:.3f}"
    )


if __name__ == "__main__":
    main()