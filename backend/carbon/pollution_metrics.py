"""
Pollution and carbon-related performance metrics.
"""

from __future__ import annotations

from typing import Dict, Iterable

import numpy as np


class PollutionMetrics:
    """Calculate basic pollution and emission metrics."""

    @staticmethod
    def total_emissions(
        emissions: Iterable[float],
    ) -> float:
        """Return the total amount of emissions."""
        values = np.asarray(list(emissions), dtype=float)

        if values.size == 0:
            return 0.0

        return float(np.sum(values))

    @staticmethod
    def mean_emissions(
        emissions: Iterable[float],
    ) -> float:
        """Return the mean emission value."""
        values = np.asarray(list(emissions), dtype=float)

        if values.size == 0:
            return 0.0

        return float(np.mean(values))

    @staticmethod
    def max_emissions(
        emissions: Iterable[float],
    ) -> float:
        """Return the maximum emission value."""
        values = np.asarray(list(emissions), dtype=float)

        if values.size == 0:
            return 0.0

        return float(np.max(values))

    @staticmethod
    def mean_concentration(
        concentration: np.ndarray,
    ) -> float:
        """Return the mean concentration."""
        values = np.asarray(concentration, dtype=float)

        if values.size == 0:
            return 0.0

        return float(np.mean(values))

    @staticmethod
    def max_concentration(
        concentration: np.ndarray,
    ) -> float:
        """Return the maximum concentration."""
        values = np.asarray(concentration, dtype=float)

        if values.size == 0:
            return 0.0

        return float(np.max(values))

    @staticmethod
    def hotspot_fraction(
        concentration: np.ndarray,
        threshold: float,
    ) -> float:
        """
        Return the fraction of cells above the concentration threshold.
        """
        if threshold < 0:
            raise ValueError("threshold must not be negative")

        values = np.asarray(concentration, dtype=float)

        if values.size == 0:
            return 0.0

        return float(np.mean(values > threshold))

    @staticmethod
    def reduction_percentage(
        baseline: float,
        improved: float,
    ) -> float:
        """
        Calculate percentage reduction from baseline to improved value.
        """
        if baseline == 0:
            return 0.0

        reduction = (
            (baseline - improved)
            / abs(baseline)
            * 100.0
        )

        return float(reduction)

    @staticmethod
    def summary(
        emissions: Iterable[float],
        concentration: np.ndarray,
        hotspot_threshold: float = 1.0,
    ) -> Dict[str, float]:
        """Return a dictionary containing the main pollution metrics."""
        emission_values = np.asarray(
            list(emissions),
            dtype=float,
        )

        concentration_values = np.asarray(
            concentration,
            dtype=float,
        )

        return {
            "total_emissions": PollutionMetrics.total_emissions(
                emission_values
            ),
            "mean_emissions": PollutionMetrics.mean_emissions(
                emission_values
            ),
            "max_emissions": PollutionMetrics.max_emissions(
                emission_values
            ),
            "mean_concentration": PollutionMetrics.mean_concentration(
                concentration_values
            ),
            "max_concentration": PollutionMetrics.max_concentration(
                concentration_values
            ),
            "hotspot_fraction": PollutionMetrics.hotspot_fraction(
                concentration_values,
                hotspot_threshold,
            ),
        }