import os
import sys
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

SUMO_CONFIG = (
    PROJECT_ROOT
    / "sumo"
    / "config"
    / "ecotwin.sumocfg"
)


def find_sumo():

    sumo_home = os.environ.get("SUMO_HOME")

    if sumo_home:

        sumo_bin = (
            Path(sumo_home)
            / "bin"
            / "sumo.exe"
        )

        if sumo_bin.exists():
            return str(sumo_bin)

    possible_paths = [
        Path("C:/Program Files (x86)/Eclipse/Sumo/bin/sumo.exe"),
        Path("C:/Program Files/Eclipse/Sumo/bin/sumo.exe"),
    ]

    for path in possible_paths:

        if path.exists():
            return str(path)

    return "sumo"


def run_baseline():

    if not SUMO_CONFIG.exists():

        raise FileNotFoundError(
            f"SUMO configuration not found:\n{SUMO_CONFIG}"
        )

    sumo = find_sumo()

    command = [
        sumo,
        "-c",
        str(SUMO_CONFIG),
        "--seed",
        "42",
    ]

    print("\n===== Starting EcoTwin Baseline =====")

    print("SUMO command:")
    print(" ".join(command))

    process = subprocess.run(
        command,
        cwd=str(PROJECT_ROOT),
        capture_output=True,
        text=True
    )

    if process.returncode != 0:

        print("\nSUMO ERROR:")
        print(process.stderr)

        raise RuntimeError(
            "SUMO baseline simulation failed."
        )

    print("\nBaseline simulation completed.")

    if process.stdout:
        print(process.stdout)

    return True


if __name__ == "__main__":
    run_baseline()