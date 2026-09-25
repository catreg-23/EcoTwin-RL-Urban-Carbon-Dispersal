import numpy as np

from backend.carbon.carbon_grid import CarbonGrid


def test_carbon_grid_creation():
    grid = CarbonGrid(width=10, height=10)

    assert grid.width == 10
    assert grid.height == 10


def test_carbon_grid_shape():
    grid = CarbonGrid(width=10, height=10)

    assert isinstance(grid.grid, np.ndarray)
    assert grid.grid.shape == (10, 10)


def test_carbon_grid_starts_empty():
    grid = CarbonGrid(width=10, height=10)

    assert np.all(grid.grid == 0)


def test_add_carbon():
    grid = CarbonGrid(width=10, height=10)

    grid.add_carbon(5, 5, 10.0)

    assert grid.grid[5, 5] == 10.0