from ppo_env import EcoTwinEnv


def main():

    print("=" * 60)
    print("EcoTwin PPO Environment Test")
    print("=" * 60)

    env = EcoTwinEnv(
        max_steps=10,
        use_gui=False
    )

    print("\nAction Space:")
    print(env.action_space)

    print("\nObservation Space:")
    print(env.observation_space)

    print("\nStarting SUMO...")

    observation, info = env.reset()

    print("\nInitial Observation:")
    print(observation)

    print("\nTraffic Lights:")
    print(info["traffic_lights"])

    for step in range(10):

        action = env.action_space.sample()

        (
            observation,
            reward,
            terminated,
            truncated,
            info
        ) = env.step(action)

        print(
            f"\nStep: {step + 1}"
        )

        print(
            f"Action: {action}"
        )

        print(
            f"Observation: {observation}"
        )

        print(
            f"Reward: {reward:.3f}"
        )

        print(
            f"CO2: {info['co2']:.3f}"
        )

        print(
            f"Waiting: {info['waiting_time']:.3f}"
        )

        if terminated or truncated:

            print(
                "\nEpisode finished."
            )

            break

    env.close()

    print("\nEnvironment test completed.")


if __name__ == "__main__":
    main()