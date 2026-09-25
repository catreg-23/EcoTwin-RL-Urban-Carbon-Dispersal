from rl.traffic_env import TrafficEnv


def test_environment_creation():
    env = TrafficEnv()

    assert env is not None


def test_environment_reset():
    env = TrafficEnv()

    result = env.reset()

    assert result is not None


def test_environment_has_step():
    env = TrafficEnv()

    assert hasattr(env, "step")


def test_environment_has_reset():
    env = TrafficEnv()

    assert hasattr(env, "reset")