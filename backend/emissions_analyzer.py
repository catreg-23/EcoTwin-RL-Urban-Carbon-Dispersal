import xml.etree.ElementTree as ET
from pathlib import Path
import csv


PROJECT_ROOT = Path(__file__).resolve().parent.parent

EMISSIONS_FILE = (
    PROJECT_ROOT
    / "sumo"
    / "output"
    / "emissions.xml"
)

BASELINE_CSV = (
    PROJECT_ROOT
    / "sumo"
    / "output"
    / "baseline_emissions.csv"
)


def analyze_emissions(emissions_file=EMISSIONS_FILE):
    """
    Read SUMO emissions.xml and calculate basic emission statistics.
    """

    emissions_file = Path(emissions_file)

    if not emissions_file.exists():
        raise FileNotFoundError(
            f"Emissions file not found: {emissions_file}"
        )

    tree = ET.parse(emissions_file)
    root = tree.getroot()

    total_co2 = 0.0
    total_fuel = 0.0
    vehicle_count = 0

    co2_values = []

    for timestep in root.findall("timestep"):

        for vehicle in timestep.findall("vehicle"):

            vehicle_count += 1

            co2 = float(
                vehicle.get("CO2", 0)
            )

            fuel = float(
                vehicle.get("fuel", 0)
            )

            total_co2 += co2
            total_fuel += fuel

            co2_values.append(co2)

    average_co2 = (
        total_co2 / vehicle_count
        if vehicle_count > 0
        else 0
    )

    maximum_co2 = (
        max(co2_values)
        if co2_values
        else 0
    )

    result = {
        "total_co2": round(total_co2, 3),
        "total_fuel": round(total_fuel, 3),
        "vehicle_count": vehicle_count,
        "average_co2": round(average_co2, 3),
        "maximum_co2": round(maximum_co2, 3),
    }

    return result


def save_emission_summary(result, output_file=BASELINE_CSV):
    """
    Save emission statistics into CSV.
    """

    output_file = Path(output_file)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=result.keys()
        )

        writer.writeheader()
        writer.writerow(result)

    return output_file


if __name__ == "__main__":

    result = analyze_emissions()

    print("\n===== EcoTwin Emission Analysis =====")

    for key, value in result.items():
        print(f"{key}: {value}")

    save_emission_summary(result)

    print("\nCSV saved successfully.")