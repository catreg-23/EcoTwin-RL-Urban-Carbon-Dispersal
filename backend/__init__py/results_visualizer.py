from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt


def load_results(file_path: str) -> Any:
    """Load simulation results from a JSON file."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Results file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def find_records(data: Any) -> list[dict[str, Any]]:
    """Extract a list of result records from common JSON structures."""
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]

    if isinstance(data, dict):
        for key in ("results", "episodes", "metrics", "data", "records"):
            value = data.get(key)

            if isinstance(value, list):
                return [item for item in value if isinstance(item, dict)]

        return [data]

    return []


def get_numeric_values(
    records: list[dict[str, Any]],
    possible_keys: tuple[str, ...],
) -> list[float]:
    """Get numeric values using several possible metric names."""
    values: list[float] = []

    for record in records:
        value = None

        for key in possible_keys:
            if key in record:
                value = record[key]
                break

        if isinstance(value, (int, float)) and not isinstance(value, bool):
            values.append(float(value))

    return values


def plot_metric(
    values: list[float],
    title: str,
    ylabel: str,
    output_path: Path,
) -> None:
    """Create and save a metric plot."""
    if not values:
        return

    episodes = list(range(1, len(values) + 1))

    plt.figure(figsize=(10, 5))
    plt.plot(episodes, values, marker="o")
    plt.xlabel("Episode")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def create_visualizations(
    input_file: str,
    output_dir: str,
) -> None:
    """Create visualization plots from simulation results."""
    data = load_results(input_file)
    records = find_records(data)

    if not records:
        raise ValueError("No result records were found in the JSON file.")

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    wait_values = get_numeric_values(
        records,
        (
            "mean_wait_time",
            "average_wait_time",
            "wait_time",
            "total_wait",
        ),
    )

    hotspot_values = get_numeric_values(
        records,
        (
            "hotspot_penalty",
            "hotspot",
            "hotspot_score",
        ),
    )

    co2_values = get_numeric_values(
        records,
        (
            "total_co2",
            "co2",
            "co2_emissions",
            "emissions",
        ),
    )

    reward_values = get_numeric_values(
        records,
        (
            "reward",
            "total_reward",
            "episode_reward",
        ),
    )

    plot_metric(
        wait_values,
        "Traffic Waiting Time",
        "Waiting Time",
        output_path / "waiting_time.png",
    )

    plot_metric(
        hotspot_values,
        "Carbon Hotspot Penalty",
        "Hotspot Penalty",
        output_path / "hotspot_penalty.png",
    )

    plot_metric(
        co2_values,
        "CO2 Emissions",
        "CO2",
        output_path / "co2_emissions.png",
    )

    plot_metric(
        reward_values,
        "Episode Reward",
        "Reward",
        output_path / "episode_reward.png",
    )

    print(f"Processed {len(records)} result records.")
    print(f"Visualization files saved to: {output_path.resolve()}")


def main() -> None:
    """Command-line entry point."""
    parser = argparse.ArgumentParser(
        description="Visualize EcoTwin simulation results."
    )

    parser.add_argument(
        "--input",
        default="results.json",
        help="Path to the simulation results JSON file.",
    )

    parser.add_argument(
        "--output",
        default="results",
        help="Directory where visualization files will be saved.",
    )

    args = parser.parse_args()

    try:
        create_visualizations(
            input_file=args.input,
            output_dir=args.output,
        )
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()