import numpy as np


class DispersionModel:

    def __init__(
        self,
        diffusion_rate=0.20
    ):

        self.diffusion_rate = diffusion_rate

    def disperse(self, grid):

        grid = np.asarray(
            grid,
            dtype=float
        )

        result = grid.copy()

        rows, cols = grid.shape

        for r in range(rows):

            for c in range(cols):

                neighbors = []

                if r > 0:
                    neighbors.append(
                        grid[r - 1, c]
                    )

                if r < rows - 1:
                    neighbors.append(
                        grid[r + 1, c]
                    )

                if c > 0:
                    neighbors.append(
                        grid[r, c - 1]
                    )

                if c < cols - 1:
                    neighbors.append(
                        grid[r, c + 1]
                    )

                if neighbors:

                    average_neighbor = np.mean(
                        neighbors
                    )

                    result[r, c] = (
                        (1 - self.diffusion_rate)
                        * grid[r, c]
                        +
                        self.diffusion_rate
                        * average_neighbor
                    )

        return result