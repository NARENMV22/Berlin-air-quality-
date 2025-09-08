import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def plot_3d_wind_pollution(df: pd.DataFrame):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(df['lon'], df['lat'], df['pollution'], c=df['wind_speed'], cmap='coolwarm')
    ax.set_xlabel('Longitude')
    ax.set_ylabel('Latitude')
    ax.set_zlabel('Pollution Levels')
    plt.show()
