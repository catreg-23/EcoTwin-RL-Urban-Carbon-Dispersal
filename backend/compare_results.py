from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = (
    PROJECT_ROOT
    / "sumo"
    / "output"
)

COMPARISON_FILE = (
    OUTPUT_DIR
    / "baseline_vs_ppo_comparison.csv"
)


def compare_results(
    baseline_file,
    ppo_file
):

    baseline_file = Path(baseline_file)
    ppo_file = Path(ppo_file)

    if not baseline_file.exists():
        raise FileNotFoundError(
            f"Baseline file not found: {baseline_file}"
        )

    if not ppo_file.exists():
        raise FileNotFoundError(
            f"PPO file not found: {ppo_file}"
        )

    baseline = pd.read_csv(baseline_file)
    ppo = pd.read_csv(ppo_file)

    baseline_row = baseline.iloc[0]
    ppo_row = ppo.iloc[0]

    metrics = [
        "total_co2",
        "total_fuel",
        "average_co2",
        "maximum_co2",
    ]

    rows = []

    for metric in metrics:

        baseline_value = float(
            baseline_row.get(metric, 0)
        )

        ppo_value = float(
            ppo_row.get(metric, 0)
        )

        improvement = 0

        if baseline_value != 0:

            improvement = (
                (baseline_value - ppo_value)
                / baseline_value
            ) * 100

        rows.append(
            {
                "metric": metric,
                "baseline": baseline_value,
                "ppo": ppo_value,
                "improvement_percent": round(
                    improvement,
                    2
                ),
            }
        )

    comparison = pd.DataFrame(rows)

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    comparison.to_csv(
        COMPARISON_FILE,
        index=False
    )

    print(
        f"\nComparison saved to:\n{COMPARISON_FILE}"
    )

    return comparison


if __name__ == "__main__":

    baseline = OUTPUT_DIR / "baseline_emissions.csv"

    ppo = OUTPUT_DIR / "ppo_evaluation_results.csv"

    result = compare_results(
        baseline,
        ppo
    )

    print("\n===== BASELINE VS PPO =====")
    print(result)