from __future__ import annotations

import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET


def analyze_emissions(xml_file: str) -> dict:
    """Analyze CO2 emissions from a SUMO emissions XML file."""

    path = Path(xml_file)

    if not path.exists():
        raise FileNotFoundError(
            f"Emission file not found: {path}"
        )

    tree = ET.parse(path)
    root = tree.getroot()

    total_co2 = 0.0
    total_co = 0.0
    total_hc = 0.0
    total_nox = 0.0
    total_fuel = 0.0

    vehicle_records = 0
    time_steps = set()

    for timestep in root.findall(".//timestep"):
        time_value = timestep.get("time")

        if time_value is not None:
            time_steps.add(time_value)

        for vehicle in timestep.findall("vehicle"):
            vehicle_records += 1

            total_co2 += float(
                vehicle.get("CO2", 0.0)
            )

            total_co += float(
                vehicle.get("CO", 0.0)
            )

            total_hc += float(
                vehicle.get("HC", 0.0)
            )

            total_nox += float(
                vehicle.get("NOx", 0.0)
            )

            total_fuel += float(
                vehicle.get("fuel", 0.0)
            )

    number_of_steps = len(time_steps)

    if number_of_steps > 0:
        average_co2 = (
            total_co2 / number_of_steps
        )
    else:
        average_co2 = 0.0

    results = {
        "total_co2": total_co2,
        "average_co2_per_timestep": average_co2,
        "total_co": total_co,
        "total_hc": total_hc,
        "total_nox": total_nox,
        "total_fuel": total_fuel,
        "vehicle_records": vehicle_records,
        "time_steps": number_of_steps,
    }

    return results


def print_results(results: dict) -> None:
    """Print emission analysis results."""

    print()
    print("=" * 60)
    print("EMISSIONS ANALYSIS")
    print("=" * 60)

    print(
        f"Total CO2                 : "
        f"{results['total_co2']:.4f}"
    )

    print(
        f"Average CO2 per timestep  : "
        f"{results['average_co2_per_timestep']:.4f}"
    )

    print(
        f"Total CO                  : "
        f"{results['total_co']:.4f}"
    )

    print(
        f"Total HC                  : "
        f"{results['total_hc']:.4f}"
    )

    print(
        f"Total NOx                 : "
        f"{results['total_nox']:.4f}"
    )

    print(
        f"Total fuel                : "
        f"{results['total_fuel']:.4f}"
    )

    print(
        f"Vehicle records           : "
        f"{results['vehicle_records']}"
    )

    print(
        f"Time steps                : "
        f"{results['time_steps']}"
    )

    print("=" * 60)


def save_results(
    results: dict,
    output_file: str,
) -> None:
    """Save emission results to a JSON file."""

    output_path = Path(output_file)

    with output_path.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            results,
            file,
            indent=4,
        )

    print(
        f"\nResults saved to: {output_path}"
    )


def main() -> None:
    """Run the emissions analyzer."""

    parser = argparse.ArgumentParser(
        description=(
            "Analyze SUMO vehicle emissions."
        )
    )

    parser.add_argument(
        "--input",
        required=True,
        help=(
            "Path to the SUMO emissions XML file."
        ),
    )

    parser.add_argument(
        "--output",
        default="emissions_results.json",
        help=(
            "Output JSON file."
        ),
    )

    args = parser.parse_args()

    try:
        results = analyze_emissions(
            args.input
        )

        print_results(results)

        save_results(
            results,
            args.output,
        )

    except (
        FileNotFoundError,
        ET.ParseError,
        ValueError,
    ) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()