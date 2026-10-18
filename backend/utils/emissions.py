
import numpy as np


def estimate_vehicle_co2(speed: float, waiting_time: float) -> float:
    """
    Estimate vehicle CO2 emission rate in mg/s.
    """

    base_co2 = 650.0

    congestion_penalty = 1.0 + (waiting_time / 10.0)

    idle_penalty = 1.3 if speed < 2.0 else 1.0

    return base_co2 * congestion_penalty * idle_penalty


class CarbonGrid:
    def _init_(
        self,
        grid_size: int = 4,
        cell_meters: float = 200.0,
        decay_rate: float = 0.92,
        diffusion_strength: float = 0.15,
    ):
        self.grid_size = grid_size
        self.cell_meters = cell_meters
        self.decay_rate = decay_rate
        self.diffusion_strength = diffusion_strength

        # Carbon concentration for every grid cell
        self.concentration = np.zeros(
            (grid_size, grid_size),
            dtype=float
        )
    def reset(self):
        self.concentration.fill(0.0)
def _diffuse(self):
    c = self.concentration

    padded = np.pad(
        c,
        1,
        mode="edge"
    )

    neighbors = (
        padded[:-2, 1:-1]
        + padded[2:, 1:-1]
        + padded[1:-1, :-2]
        + padded[1:-1, 2:]
        + padded[:-2, :-2]
        + padded[:-2, 2:]
        + padded[2:, :-2]
        + padded[2:, 2:]
    )

    return (
        c * (1.0 - self.diffusion_strength)
        + (neighbors / 8.0) * self.diffusion_strength
    )
    def _node_index(self, node_id):

        node_id = str(node_id)

        if node_id.startswith("n"):
            node_id = node_id[1:]

        parts = node_id.split("_")

        if len(parts) != 2:
            raise ValueError(
                f"Invalid node ID: {node_id}"
            )

        return int(parts[0]), int(parts[1])
def step(self, edges):
    # Diffuse existing pollution and apply decay
    self.concentration = (
        self._diffuse() * self.decay_rate
    )

    # Add new emissions
    for edge in edges:
        try:
            i1, j1 = self._node_index(edge.from_node)
            i2, j2 = self._node_index(edge.to_node)
        except (ValueError, AttributeError):
            continue

        emission = float(
            getattr(edge, "co2_mg", 0.0)
        )

        for i, j in (
            (i1, j1),
            (i2, j2),
        ):
            if (
                0 <= i < self.grid_size
                and 0 <= j < self.grid_size
            ):
                self.concentration[i, j] += emission * 0.5
                    

    def hotspot_penalty(self):

        return float(
            np.sum(
                self.concentration ** 2
            )
        )

    def total_mass(self):

        return float(
            np.sum(
                self.concentration
            )
        )

    def as_heatmap_payload(self):

        payload = []

        for i in range(self.grid_size):

            for j in range(self.grid_size):

                payload.append(
                    {
                        "x": i * self.cell_meters,
                        "y": j * self.cell_meters,
                        "concentration": round(
                            float(
                                self.concentration[i, j]
                            ),
                            2,
                        ),
                    }
                )

        return payload