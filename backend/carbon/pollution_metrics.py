import numpy as np


def calculate_pollution_metrics(grid):

    grid = np.asarray(
        grid,
        dtype=float
    )

    total = float(
        np.sum(grid)
    )

    average = float(
        np.mean(grid)
    )

    maximum = float(
        np.max(grid)
    )

    if maximum == 0:
        hotspot_level = "Low"

    elif maximum < 100:
        hotspot_level = "Low"

    elif maximum < 300:
        hotspot_level = "Medium"

    else:
        hotspot_level = "High"

    return {
        "total_co2": round(total, 3),
        "average_co2": round(average, 3),
        "maximum_co2": round(maximum, 3),
        "hotspot_level": hotspot_level,
    }