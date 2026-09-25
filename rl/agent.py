from __future__ import annotations

import random
from collections import defaultdict
from typing import DefaultDict, Tuple


State = Tuple[int, ...]


class QLearningAgent:
    """
    Simple tabular Q-learning agent for the EcoTwin traffic environment.
    """

    def _init_(
        self,
        action_size: int,
        learning_rate: float = 0.1,
        discount_factor: float = 0.95,
        epsilon: float = 1.0,
        epsilon_min: float = 0.05,
        epsilon_decay: float = 0.995,
    ) -> None:
        self.action_size = action_size

        self.learning_rate = learning_rate
        self.discount_factor = discount_factor

        self.epsilon = epsilon
        self.epsilon_min = epsilon_min
        self.epsilon_decay = epsilon_decay

        self.q_table: DefaultDict[State, list[float]] = defaultdict(
            lambda: [0.0] * self.action_size
        )

    def choose_action(self, state: State) -> int:
        """
        Select an action using epsilon-greedy exploration.
        """

        state = tuple(int(value) for value in state)

        if random.random() < self.epsilon:
            return random.randrange(self.action_size)

        q_values = self.q_table[state]
        max_q = max(q_values)

        best_actions = [
            index
            for index, value in enumerate(q_values)
            if value == max_q
        ]

        return random.choice(best_actions)

    def update(
        self,
        state: State,
        action: int,
        reward: float,
        next_state: State,
        done: bool = False,
    ) -> None:
        """
        Update the Q-table using the Q-learning rule.
        """

        state = tuple(int(value) for value in state)
        next_state = tuple(int(value) for value in next_state)

        current_q = self.q_table[state][action]

        if done:
            target = reward
        else:
            next_max_q = max(self.q_table[next_state])
            target = reward + self.discount_factor * next_max_q

        self.q_table[state][action] += (
            self.learning_rate * (target - current_q)
        )

    def decay_epsilon(self) -> None:
        """
        Reduce exploration after each episode.
        """

        self.epsilon = max(
            self.epsilon_min,
            self.epsilon * self.epsilon_decay,
        )

    def save(self, filename: str) -> None:
        """
        Save Q-table to a pickle file.
        """

        import pickle

        with open(filename, "wb") as file:
            pickle.dump(dict(self.q_table), file)

    def load(self, filename: str) -> None:
        """
        Load Q-table from a pickle file.
        """

        import pickle

        with open(filename, "rb") as file:
            data = pickle.load(file)

        self.q_table = defaultdict(
            lambda: [0.0] * self.action_size,
            data,
        )