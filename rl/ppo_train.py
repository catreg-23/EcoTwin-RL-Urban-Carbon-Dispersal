from pathlib import Path

from ray.rllib.algorithms.ppo import PPOConfig
from ray.tune.registry import register_env

from ppo_env import EcoTwinEnv


# ============================================================
# PATH
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CHECKPOINT_DIR = (
    PROJECT_ROOT
    / "rl"
    / "checkpoints"
)


# ============================================================
# ENVIRONMENT CREATOR
# ============================================================

def env_creator(config):

    return EcoTwinEnv(
        max_steps=config.get(
            "max_steps",
            500
        ),

        use_gui=config.get(
            "use_gui",
            False
        )
    )


register_env(
    "EcoTwinEnv",
    env_creator
)


# ============================================================
# PPO CONFIGURATION
# ============================================================

config = (
    PPOConfig()

    .environment(
        env="EcoTwinEnv",
        env_config={
            "max_steps": 500,
            "use_gui": False
        }
    )

    .framework(
        "torch"
    )

    .env_runners(
        num_env_runners=0
    )

    .training(
        lr=0.0003,
        gamma=0.99,
        lambda_=0.95,
        train_batch_size=4000,
        minibatch_size=128,
        num_epochs=10,
        clip_param=0.2
    )
)


# ============================================================
# BUILD PPO
# ============================================================

algo = config.build()


# ============================================================
# TRAIN
# ============================================================

print("=" * 60)
print("EcoTwin PPO Training")
print("=" * 60)

CHECKPOINT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


for iteration in range(10):

    result = algo.train()

    episode_reward = result.get(
        "env_runners",
        {}
    ).get(
        "episode_return_mean",
        None
    )

    episode_length = result.get(
        "env_runners",
        {}
    ).get(
        "episode_len_mean",
        None
    )

    print(
        f"\nIteration: {iteration + 1}"
    )

    print(
        f"Episode Reward: {episode_reward}"
    )

    print(
        f"Episode Length: {episode_length}"
    )

    # --------------------------------------------------------
    # Save checkpoint every iteration
    # --------------------------------------------------------

    checkpoint = algo.save(
        str(CHECKPOINT_DIR)
    )

    print(
        f"Checkpoint: {checkpoint}"
    )


algo.stop()

print("\nPPO training completed.")