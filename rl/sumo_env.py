def step(self, action: int):
    """Apply an action and advance the SUMO environment by one step."""

    action = int(action)

    if not self.action_space.contains(action):
        raise ValueError(f"Invalid action: {action}")

    self.step_count += 1

    # Apply traffic-signal action
    if action == 1:
        self.current_phase += 1

    elif action == 2:
        self.current_phase -= 1

    # Keep phase inside valid range
    if self.current_phase < 0:
        self.current_phase = 0

    if self.current_phase >= self.n_phases:
        self.current_phase = self.n_phases - 1

    # If SUMO is connected, apply the phase
    if self.traci is not None:
        try:
            for traffic_light_id in self.traci.trafficlight.getIDList():
                self.traci.trafficlight.setPhase(
                    traffic_light_id,
                    self.current_phase,
                )

            self.traci.simulationStep()

        except Exception:
            # Keep the environment usable even when SUMO is unavailable.
            pass

    # Get the next observation
    observation = self._get_observation()

    # Calculate reward
    reward = self._calculate_reward(observation)

    # Episode termination
    terminated = False
    truncated = self.step_count >= self.max_steps

    info = {
        "step": self.step_count,
        "action": action,
        "phase": self.current_phase,
        "sumo_connected": self.traci is not None,
    }

    return observation, reward, terminated, truncated, info