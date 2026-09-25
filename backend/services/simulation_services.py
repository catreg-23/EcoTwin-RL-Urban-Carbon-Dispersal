"""
Simulation service for the EcoTwin RL Urban Carbon Dispersal project.
"""

from typing import Any, Dict

from backend.api.simulation import Simulation


class SimulationService:
    """Provides service-level operations for the simulation."""

    def _init_(self, simulation: Simulation | None = None) -> None:
        self.simulation = simulation if simulation is not None else Simulation()

    def get_state(self) -> Dict[str, Any]:
        """Return the current simulation state."""
        return self.simulation.get_state()

    def reset(self) -> Dict[str, Any]:
        """Reset the simulation."""
        return self.simulation.reset()

    def step(self) -> Dict[str, Any]:
        """Advance the simulation by one step."""
        return self.simulation.advance()

    def stop(self) -> Dict[str, Any]:
        """Stop the simulation."""
        return self.simulation.stop()


simulation_service = SimulationService()