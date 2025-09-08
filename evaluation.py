from sklearn.metrics import mean_squared_error, r2_score
import json

def evaluate_regression(y_true, y_pred, out_path="results/evaluation_metrics.json"):
    mse = mean_squared_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    metrics = {"MSE": mse, "R2": r2}

    with open(out_path, 'w') as f:
        json.dump(metrics, f, indent=4)
    return metrics
