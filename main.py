from simulation.raster_utils import load_raster
from simulation.ca_model import evolve
from simulation.animation import animate_fire

# Updated base path for real raster dataset
base = 'data/real_demo_data/'

# Load rasters
wind = load_raster(base + 'wind.tif')
slope = load_raster(base + 'slope.tif')
fuel = load_raster(base + 'fuel.tif')
grid = load_raster(base + 'initial_fire.tif')

# Run simulation
frames = [grid]
for _ in range(20):
    grid = evolve(grid, wind, slope, fuel)
    frames.append(grid)

# Display animation
animate_fire(frames)


