import rasterio

def load_raster(path):
    with rasterio.open(path) as src:
        return src.read(1).astype(float)
