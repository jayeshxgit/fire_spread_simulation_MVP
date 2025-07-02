import numpy as np
import rasterio

# Choose a real VIIRS image (adjust filename)
input_path = 'data/TS-SatFire/20777397/virrs_day/image_01.tif'  # <- update this filename
output_path = 'data/TS-SatFire/20777397/initial_fire.tif'

with rasterio.open(input_path) as src:
    viirs = src.read(1)
    profile = src.profile

# Threshold: mark pixels >100 as fire
binary_fire = (viirs > 100).astype(np.uint8)
profile.update(dtype=rasterio.uint8, count=1)

with rasterio.open(output_path, 'w', **profile) as dst:
    dst.write(binary_fire, 1)

print("✅ initial_fire.tif created!")
