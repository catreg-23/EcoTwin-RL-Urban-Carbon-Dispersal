from __future__ import annotations

import argparse
import csv
import os
from typing import Any

from rl.agent import QLearningAgent
from rl.traffic_env import TrafficEnv


def train(
    episodes: int = 100,
    max_steps: int = 500,
    learning_rate: float = 0.1,
    discount_factor: float = 0.95,
    epsilon: float = 1.0,
    epsilon_decay: float = 0.995,
    epsilon_min: float = 0.05,
) -> list[dict[str, Any]]:
    """Train the Q-learning agent."""

    if episodes <= 0:
        raise ValueError("episodes must be greater than 0")

    if max_steps <= 0:
        raise ValueError("max_steps must be greater than 0")

    env = TrafficEnv()

    agent = QLearningAgent(
        learning_rate=learning_rate,
        discount_factor=discount_factor,
        epsilon=epsilon,
        epsilon_decay=epsilon_decay,
        epsilon_min=epsilon_min,
    )

    results: list[dict[str, Any]] = []

    try:
        for episode in range(1, episodes + 1):

            reset_result = env.reset()

            if isinstance(reset_result, tuple):
                state = reset_result[0]
            else:
                state = reset_result

            total_reward = 0.0

            for step in range(1, max_steps + 1):

                action = agent.choose_action(state)

                result = env.step(action)

                if len(result) == 5:
                    (
                        next_state,
                        reward,
                        terminated,
                        truncated,
                        info,
                    ) = result

                    done = bool(terminated or truncated)

                elif len(result) == 4:
                    (
                        next_state,
                        reward,
                        done,
                        info,
                    ) = result

                    done = bool(done)

                else:
                    raise RuntimeError(
                        "Environment step() must return "
                        "4 or 5 values."
                    )

                reward = float(reward)

                agent.learn(
                    state,
                    action,
                    reward,
                    next_state,
                    done,
                )

                state = next_state
                total_reward += reward

                if done:
                    break

            agent.decay_epsilon()

            episode_result = {
                "episode": episode,
                "steps": step,
                "total_reward": total_reward,
                "epsilon": agent.epsilon,
            }

            results.append(episode_result)

            print(
                f"Episode {episode:03d} | "
                f"Steps: {step:03d} | "
                f"Reward: {total_reward:.3f} | "
                f"Epsilon: {agent.epsilon:.4f}"
            )

    finally:
        close_method = getattr(env, "close", None)

        if callable(close_method):
            close_method()

    return results


def save_results(
    results: list[dict[str, Any]],
    output_path: str = "sumo/output/rl_training_results.csv",
) -> None:
    """Save training results to CSV."""

    directory = os.path.dirname(output_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    if not results:
        return

    fieldnames = [
        "episode",
        "steps",
        "total_reward",
        "epsilon",
    ]

    with open(
        output_path,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()

        for result in results:
            writer.writerow(result)

    print(
        f"\nTraining results saved to: {output_path}"
    )


def save_agent(
    agent: QLearningAgent,
    output_path: str = "sumo/output/q_table.pkl",
) -> None:
    """Save the trained Q-table."""

    directory = os.path.dirname(output_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    agent.save(output_path)

    print(
        f"Q-table saved to: {output_path}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Train the EcoTwin Q-learning traffic agent."
    )

    parser.add_argument(
        "--episodes",
        type=int,
        default=100,
        help="Number of training episodes.",
    )

    parser.add_argument(
        "--max-steps",
        type=int,
        default=500,
        help="Maximum steps per episode.",
    )

    parser.add_argument(
        "--learning-rate",
        type=float,
        default=0.1,
        help="Q-learning learning rate.",
    )

    parser.add_argument(
        "--discount-factor",
        type=float,
        default=0.95,
        help="Q-learning discount factor.",
    )

    parser.add_argument(
        "--epsilon",
        type=float,
        default=1.0,
        help="Initial exploration rate.",
    )

    parser.add_argument(
        "--epsilon-decay",
        type=float,
        default=0.995,
        help="Exploration decay rate.",
    )

    parser.add_argument(
        "--epsilon-min",
        type=float,
        default=0.05,
        help="Minimum exploration rate.",
    )

    parser.add_argument(
        "--output",
        type=str,
        default="sumo/output/rl_training_results.csv",
        help="Training CSV output path.",
    )

    args = parser.parse_args()

    results = train(
        episodes=args.episodes,
        max_steps=args.max_steps,
        learning_rate=args.learning_rate,
        discount_factor=args.discount_factor,
        epsilon=args.epsilon,
        epsilon_decay=args.epsilon_decay,
        epsilon_min=args.epsilon_min,
    )

    save_results(
        results,
        args.output,
    )

    print("\nTraining completed successfully.")


if __name__ == "__main__":
    main()