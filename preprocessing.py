import rasterio
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def load_sentinel_image(path: str):
    with rasterio.open(path) as src:
        return src.read(1), src.transform

def load_climate_data(path: str):
    return pd.read_csv(path, parse_dates=["date"])

def scale_features(df: pd.DataFrame):
    scaler = StandardScaler()
    scaled = scaler.fit_transform(df)
    return pd.DataFrame(scaled, columns=df.columns)
