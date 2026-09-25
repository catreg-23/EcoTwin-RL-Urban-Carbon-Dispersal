from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_results(file_path: str) -> dict:
    """Load results from a JSON file."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Results file not found: {path}"
        )

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError(
            f"Expected a JSON object in {path}"
        )

    return data


def get_metric(data: dict, key: str) -> float:
    """Get a numeric metric safely."""
    value = data.get(key, 0.0)

    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def percentage_change(
    baseline: float,
    rl: float,
) -> float:
    """Calculate percentage change."""
    if baseline == 0:
        return 0.0

    return ((rl - baseline) / baseline) * 100.0


def compare_results(
    baseline: dict,
    rl: dict,
) -> dict:
    """Compare baseline results with RL results."""

    metrics = [
        "total_reward",
        "mean_wait_time",
        "hotspot_penalty",
        "total_co2",
    ]

    comparison = {}

    for metric in metrics:
        baseline_value = get_metric(
            baseline,
            metric,
        )

        rl_value = get_metric(
            rl,
            metric,
        )

        comparison[metric] = {
            "baseline": baseline_value,
            "rl": rl_value,
            "difference": (
                rl_value - baseline_value
            ),
            "percentage_change": percentage_change(
                baseline_value,
                rl_value,
            ),
        }

    return comparison


def print_comparison(
    comparison: dict,
) -> None:
    """Display comparison results."""

    print()
    print("=" * 70)
    print("BASELINE VS RL RESULTS")
    print("=" * 70)

    for metric, values in comparison.items():
        print()
        print(metric)
        print(
            f"  Baseline          : "
            f"{values['baseline']:.4f}"
        )
        print(
            f"  RL                : "
            f"{values['rl']:.4f}"
        )
        print(
            f"  Difference        : "
            f"{values['difference']:.4f}"
        )
        print(
            f"  Percentage change : "
            f"{values['percentage_change']:.2f}%"
        )

    print()
    print("=" * 70)


def save_comparison(
    comparison: dict,
    output_file: str,
) -> None:
    """Save comparison results to JSON."""

    path = Path(output_file)

    with path.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            comparison,
            file,
            indent=4,
        )

    print(
        f"\nComparison saved to: {path}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Compare baseline and RL "
            "simulation results."
        )
    )

    parser.add_argument(
        "--baseline",
        required=True,
        help=(
            "Path to baseline results "
            "JSON file."
        ),
    )

    parser.add_argument(
        "--rl",
        required=True,
        help=(
            "Path to RL results JSON file."
        ),
    )

    parser.add_argument(
        "--output",
        default="comparison_results.json",
        help=(
            "Output JSON file."
        ),
    )

    args = parser.parse_args()

    try:
        baseline_results = load_results(
            args.baseline
        )

        rl_results = load_results(
            args.rl
        )

        comparison = compare_results(
            baseline_results,
            rl_results,
        )

        print_comparison(
            comparison
        )

        save_comparison(
            comparison,
            args.output,
        )

    except (
        FileNotFoundError,
        ValueError,
        json.JSONDecodeError,
    ) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()