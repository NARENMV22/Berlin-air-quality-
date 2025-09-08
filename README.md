# Pollution Prediction & Policy Reform (Berlin)

## Overview
This project analyzes pollution patterns using Sentinel satellite images, climate parameters, and industrial data for Berlin.

### Features
- **Spatiotemporal Modeling**: LSTM on Sentinel data.
- **Climate Mapping**: Time series with 3D wind & pollution mapping.
- **Policy Reforming**: Encoder-based NN for industrial pollution estimation.

### Structure
- `data/` : Raw data (Sentinel, climate, industry emissions).
- `src/` : Core scripts for preprocessing, models, and evaluation.
- `notebooks/` : Jupyter exploration.
- `models/` : Saved trained models.
- `results/` : Evaluation results and visualizations.

### Evaluation Metrics
- Mean Squared Error (MSE)
- R² Score
