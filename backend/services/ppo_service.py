import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent.parent
)

RL_DIR = PROJECT_ROOT / "rl"


class PPOService:

    def __init__(self):

        self.training = False

    def train(self):

        script = RL_DIR / "ppo_train.py"

        if not script.exists():

            raise FileNotFoundError(
                f"PPO training file not found: {script}"
            )

        self.training = True

        try:

            process = subprocess.Popen(
                [
                    sys.executable,
                    str(script)
                ],
                cwd=str(PROJECT_ROOT)
            )

            return {
                "status": "started",
                "process_id": process.pid
            }

        except Exception:

            self.training = False

            raise

    def evaluate(self):

        script = RL_DIR / "ppo_evaluate.py"

        if not script.exists():

            raise FileNotFoundError(
                f"PPO evaluation file not found: {script}"
            )

        process = subprocess.Popen(
            [
                sys.executable,
                str(script)
            ],
            cwd=str(PROJECT_ROOT)
        )

        return {
            "status": "evaluation_started",
            "process_id": process.pid
        }


ppo_service = PPOService()