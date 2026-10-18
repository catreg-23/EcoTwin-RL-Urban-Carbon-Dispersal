from rl.ppo_env import EcoTwinEnv
def test_environment(): assert EcoTwinEnv().observation_space.shape==(25,)
