"""
Train the EcoTwin Q-learning agent.
"""

from __future__ import annotations

import pickle
from pathlib import Path

from .agent import QLearningAgent
from .traffic_env import TrafficEnvironment


def train(
    episodes: int = 100,
    max_steps: int = 100,
) -> QLearningAgent:
    """Train the Q-learning agent."""

    env = TrafficEnvironment(
        n_phases=4,
        max_steps=max_steps,
    )

    agent = QLearningAgent(
        n_actions=4,
        learning_rate=0.1,
        discount_factor=0.95,
        epsilon=1.0,
        epsilon_min=0.05,
        epsilon_decay=0.995,
    )

    rewards = []

    for episode in range(episodes):
        state, _ = env.reset()
        total_reward = 0.0

        for _ in range(max_steps):
            action = agent.choose_action(state)

            next_state, reward, terminated, truncated, _ = (
                env.step(action)
            )

            done = terminated or truncated

            agent.update(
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
        rewards.append(total_reward)

        if (episode + 1) % 10 == 0:
            print(
                f"Episode {episode + 1}/{episodes} | "
                f"Reward: {total_reward:.2f} | "
                f"Epsilon: {agent.epsilon:.3f}"
            )

    output_dir = Path("sumo/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    q_table_path = output_dir / "q_table.pkl"

    with q_table_path.open("wb") as file:
        pickle.dump(agent.q_table, file)

    print(f"\nQ-table saved to: {q_table_path}")

    return agent


if __name__ == "__main__":
    train()