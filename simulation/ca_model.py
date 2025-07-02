import numpy as np

def evolve(grid, wind, slope, fuel):
    new_grid = grid.copy()
    rows, cols = grid.shape

    for i in range(1, rows - 1):
        for j in range(1, cols - 1):
            if grid[i, j] == 1:  # currently burning
                new_grid[i, j] = 2  # mark as burned
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:
                        ni, nj = i + di, j + dj
                        if grid[ni, nj] == 0:
                            prob = fire_probability(wind[ni, nj], slope[ni, nj], fuel[ni, nj])
                            if np.random.rand() < prob:
                                new_grid[ni, nj] = 1
    return new_grid

def fire_probability(wind, slope, fuel):
    return 0.1 + 0.3 * wind + 0.3 * slope + 0.3 * fuel
