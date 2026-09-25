"""
Simple atmospheric carbon dispersion models.

The Gaussian model provides a lightweight approximation suitable
for simulation and reinforcement-learning experiments.
"""

from __future__ import annotations

import math

import numpy as np


class GaussianDispersionModel:
    """Gaussian plume approximation for pollutant dispersion."""

    def _init_(
        self,
        wind_speed: float = 2.0,
        sigma_y: float = 1.0,
        sigma_z: float = 1.0,
    ) -> None:
        if wind_speed <= 0:
            raise ValueError("wind_speed must be greater than 0")

        if sigma_y <= 0:
            raise ValueError("sigma_y must be greater than 0")

        if sigma_z <= 0:
            raise ValueError("sigma_z must be greater than 0")

        self.wind_speed = float(wind_speed)
        self.sigma_y = float(sigma_y)
        self.sigma_z = float(sigma_z)

    def concentration(
        self,
        emission_rate: float,
        distance_downwind: float,
        distance_crosswind: float = 0.0,
        source_height: float = 1.0,
        receptor_height: float = 1.0,
    ) -> float:
        """
        Calculate concentration at a receptor using a Gaussian plume model.
        """
        if emission_rate < 0:
            raise ValueError("emission_rate must not be negative")

        if distance_downwind <= 0:
            return 0.0

        if source_height < 0 or receptor_height < 0:
            raise ValueError(
                "source_height and receptor_height must not be negative"
            )

        x = float(distance_downwind)
        y = float(distance_crosswind)
        h = float(source_height)
        z = float(receptor_height)

        sy = self._sigma_y_at_distance(x)
        sz = self._sigma_z_at_distance(x)

        denominator = (
            2.0
            * math.pi
            * self.wind_speed
            * sy
            * sz
        )

        lateral_term = math.exp(
            -(y * 2) / (2.0 * sy * 2)
        )

        vertical_term_1 = math.exp(
            -((z - h) * 2) / (2.0 * sz * 2)
        )

        vertical_term_2 = math.exp(
            -((z + h) * 2) / (2.0 * sz * 2)
        )

        concentration = (
            emission_rate
            / denominator
            * lateral_term
            * (vertical_term_1 + vertical_term_2)
        )

        return max(0.0, float(concentration))

    def concentration_grid(
        self,
        emission_rate: float,
        x_values: np.ndarray,
        y_values: np.ndarray,
        source_x: float = 0.0,
        source_y: float = 0.0,
        source_height: float = 1.0,
        receptor_height: float = 1.0,
    ) -> np.ndarray:
        """
        Calculate concentration values over a 2D coordinate grid.

        x_values represent the downwind direction.
        y_values represent the crosswind direction.
        """
        x_array = np.asarray(x_values, dtype=float)
        y_array = np.asarray(y_values, dtype=float)

        result = np.zeros(
            (y_array.size, x_array.size),
            dtype=float,
        )

        for row, y_value in enumerate(y_array):
            for column, x_value in enumerate(x_array):
                downwind = x_value - source_x
                crosswind = y_value - source_y

                if downwind <= 0:
                    result[row, column] = 0.0
                    continue

                result[row, column] = self.concentration(
                    emission_rate=emission_rate,
                    distance_downwind=downwind,
                    distance_crosswind=crosswind,
                    source_height=source_height,
                    receptor_height=receptor_height,
                )

        return result

    def _sigma_y_at_distance(self, distance: float) -> float:
        """Return lateral dispersion coefficient."""
        return max(
            self.sigma_y,
            self.sigma_y * math.sqrt(distance),
        )

    def _sigma_z_at_distance(self, distance: float) -> float:
        """Return vertical dispersion coefficient."""
        return max(
            self.sigma_z,
            self.sigma_z * math.sqrt(distance),
        )