"""
Carbon concentration grid utilities.

This module stores emission and concentration values on a 2D grid.
"""

from __future__ import annotations

from typing import Tuple

import numpy as np


class CarbonGrid:
    """A two-dimensional grid for storing carbon-related values."""

    def _init_(
        self,
        width: int = 20,
        height: int = 20,
        cell_size: float = 10.0,
    ) -> None:
        if width <= 0:
            raise ValueError("width must be greater than 0")

        if height <= 0:
            raise ValueError("height must be greater than 0")

        if cell_size <= 0:
            raise ValueError("cell_size must be greater than 0")

        self.width = int(width)
        self.height = int(height)
        self.cell_size = float(cell_size)

        self.emissions = np.zeros(
            (self.height, self.width),
            dtype=np.float64,
        )

        self.concentration = np.zeros(
            (self.height, self.width),
            dtype=np.float64,
        )

    @property
    def shape(self) -> Tuple[int, int]:
        """Return the grid shape as (height, width)."""
        return self.height, self.width

    def reset(self) -> None:
        """Clear all emissions and concentrations."""
        self.emissions.fill(0.0)
        self.concentration.fill(0.0)

    def clear_emissions(self) -> None:
        """Clear only the emission grid."""
        self.emissions.fill(0.0)

    def clear_concentration(self) -> None:
        """Clear only the concentration grid."""
        self.concentration.fill(0.0)

    def add_emission(
        self,
        x: int,
        y: int,
        amount: float,
    ) -> None:
        """Add an emission amount to one grid cell."""
        self._validate_coordinates(x, y)

        if amount < 0:
            raise ValueError("amount must not be negative")

        self.emissions[y, x] += float(amount)

    def set_emission(
        self,
        x: int,
        y: int,
        amount: float,
    ) -> None:
        """Set the emission amount of one grid cell."""
        self._validate_coordinates(x, y)

        if amount < 0:
            raise ValueError("amount must not be negative")

        self.emissions[y, x] = float(amount)

    def get_emission(
        self,
        x: int,
        y: int,
    ) -> float:
        """Return the emission value at one grid cell."""
        self._validate_coordinates(x, y)
        return float(self.emissions[y, x])

    def set_concentration(
        self,
        x: int,
        y: int,
        value: float,
    ) -> None:
        """Set the concentration at one grid cell."""
        self._validate_coordinates(x, y)

        if value < 0:
            raise ValueError("concentration must not be negative")

        self.concentration[y, x] = float(value)

    def get_concentration(
        self,
        x: int,
        y: int,
    ) -> float:
        """Return the concentration at one grid cell."""
        self._validate_coordinates(x, y)
        return float(self.concentration[y, x])

    def total_emissions(self) -> float:
        """Return the total emission across the complete grid."""
        return float(np.sum(self.emissions))

    def mean_concentration(self) -> float:
        """Return the average concentration across the grid."""
        return float(np.mean(self.concentration))

    def max_concentration(self) -> float:
        """Return the maximum concentration on the grid."""
        return float(np.max(self.concentration))

    def as_array(self) -> np.ndarray:
        """Return a copy of the concentration grid."""
        return self.concentration.copy()

    def emission_array(self) -> np.ndarray:
        """Return a copy of the emission grid."""
        return self.emissions.copy()

    def _validate_coordinates(
        self,
        x: int,
        y: int,
    ) -> None:
        if not 0 <= x < self.width:
            raise IndexError(f"x must be between 0 and {self.width - 1}")

        if not 0 <= y < self.height:
            raise IndexError(f"y must be between 0 and {self.height - 1}")