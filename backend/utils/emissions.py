"""
Emission calculation utilities for the EcoTwin RL Urban Carbon Dispersal project.

This module provides simple, reusable functions for estimating vehicle
carbon-dioxide emissions from traffic activity.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping, Optional


@dataclass(frozen=True)
class EmissionResult:
    """Stores the calculated emission information."""

    distance_km: float
    fuel_liters: float
    co2_kg: float


# Default emission factors.
# Values are approximate and can be replaced with project-specific factors.
DEFAULT_CO2_KG_PER_LITER = 2.31
DEFAULT_FUEL_CONSUMPTION_L_PER_100KM = 8.0


def calculate_fuel_consumption(
    distance_km: float,
    fuel_consumption_l_per_100km: float = DEFAULT_FUEL_CONSUMPTION_L_PER_100KM,
) -> float:
    """
    Calculate fuel consumed for a given travel distance.

    Args:
        distance_km: Distance travelled in kilometres.
        fuel_consumption_l_per_100km: Vehicle fuel consumption.

    Returns:
        Fuel consumed in litres.
    """
    if distance_km < 0:
        raise ValueError("distance_km cannot be negative.")

    if fuel_consumption_l_per_100km < 0:
        raise ValueError("fuel_consumption_l_per_100km cannot be negative.")

    return (distance_km / 100.0) * fuel_consumption_l_per_100km


def calculate_co2_emission(
    distance_km: float,
    fuel_consumption_l_per_100km: float = DEFAULT_FUEL_CONSUMPTION_L_PER_100KM,
    co2_kg_per_liter: float = DEFAULT_CO2_KG_PER_LITER,
) -> float:
    """
    Calculate CO2 emissions for a travelled distance.

    Returns:
        CO2 emissions in kilograms.
    """
    if co2_kg_per_liter < 0:
        raise ValueError("co2_kg_per_liter cannot be negative.")

    fuel_liters = calculate_fuel_consumption(
        distance_km,
        fuel_consumption_l_per_100km,
    )

    return fuel_liters * co2_kg_per_liter


def calculate_emission_result(
    distance_km: float,
    fuel_consumption_l_per_100km: float = DEFAULT_FUEL_CONSUMPTION_L_PER_100KM,
    co2_kg_per_liter: float = DEFAULT_CO2_KG_PER_LITER,
) -> EmissionResult:
    """
    Calculate distance, fuel usage, and CO2 emissions together.
    """
    fuel_liters = calculate_fuel_consumption(
        distance_km,
        fuel_consumption_l_per_100km,
    )

    co2_kg = fuel_liters * co2_kg_per_liter

    return EmissionResult(
        distance_km=distance_km,
        fuel_liters=fuel_liters,
        co2_kg=co2_kg,
    )


def calculate_vehicle_emission(
    distance_km: float,
    vehicle_count: int = 1,
    fuel_consumption_l_per_100km: float = DEFAULT_FUEL_CONSUMPTION_L_PER_100KM,
    co2_kg_per_liter: float = DEFAULT_CO2_KG_PER_LITER,
) -> float:
    """
    Calculate total CO2 emissions for multiple vehicles.
    """
    if vehicle_count < 0:
        raise ValueError("vehicle_count cannot be negative.")

    emission_per_vehicle = calculate_co2_emission(
        distance_km,
        fuel_consumption_l_per_100km,
        co2_kg_per_liter,
    )

    return emission_per_vehicle * vehicle_count


def calculate_total_emission(
    distances_km: Iterable[float],
    fuel_consumption_l_per_100km: float = DEFAULT_FUEL_CONSUMPTION_L_PER_100KM,
    co2_kg_per_liter: float = DEFAULT_CO2_KG_PER_LITER,
) -> float:
    """
    Calculate total CO2 emissions for multiple trips.
    """
    total = 0.0

    for distance_km in distances_km:
        total += calculate_co2_emission(
            distance_km,
            fuel_consumption_l_per_100km,
            co2_kg_per_liter,
        )

    return total


def estimate_emission_from_traffic(
    vehicle_count: int,
    average_distance_km: float,
    fuel_consumption_l_per_100km: float = DEFAULT_FUEL_CONSUMPTION_L_PER_100KM,
    co2_kg_per_liter: float = DEFAULT_CO2_KG_PER_LITER,
) -> float:
    """
    Estimate total CO2 emissions from traffic volume.
    """
    if vehicle_count < 0:
        raise ValueError("vehicle_count cannot be negative.")

    if average_distance_km < 0:
        raise ValueError("average_distance_km cannot be negative.")

    return calculate_vehicle_emission(
        average_distance_km,
        vehicle_count,
        fuel_consumption_l_per_100km,
        co2_kg_per_liter,
    )


def emission_summary(
    distance_km: float,
    vehicle_count: int = 1,
    fuel_consumption_l_per_100km: float = DEFAULT_FUEL_CONSUMPTION_L_PER_100KM,
    co2_kg_per_liter: float = DEFAULT_CO2_KG_PER_LITER,
) -> Mapping[str, float]:
    """
    Return emission information as a dictionary.

    This format is convenient for APIs, JSON responses, and visualizers.
    """
    total_co2 = calculate_vehicle_emission(
        distance_km,
        vehicle_count,
        fuel_consumption_l_per_100km,
        co2_kg_per_liter,
    )

    fuel_per_vehicle = calculate_fuel_consumption(
        distance_km,
        fuel_consumption_l_per_100km,
    )

    return {
        "distance_km": float(distance_km),
        "vehicle_count": float(vehicle_count),
        "fuel_liters": float(fuel_per_vehicle * vehicle_count),
        "co2_kg": float(total_co2),
    }


def kg_to_grams(kg: float) -> float:
    """Convert kilograms to grams."""
    return kg * 1000.0


def grams_to_kg(grams: float) -> float:
    """Convert grams to kilograms."""
    return grams / 1000.0


_all_ = [
    "EmissionResult",
    "DEFAULT_CO2_KG_PER_LITER",
    "DEFAULT_FUEL_CONSUMPTION_L_PER_100KM",
    "calculate_fuel_consumption",
    "calculate_co2_emission",
    "calculate_emission_result",
    "calculate_vehicle_emission",
    "calculate_total_emission",
    "estimate_emission_from_traffic",
    "emission_summary",
    "kg_to_grams",
    "grams_to_kg",
]