import pandas as pd
import numpy as np
import os

def generate_data(output_path="data/ev_data.csv"):
    np.random.seed(42)
    n = 500

    data = pd.DataFrame({
        "timestamp": pd.date_range(start="2026-01-01", periods=n, freq="min"),
        "voltage": np.random.normal(230, 5, n),
        "current": np.random.normal(32, 3, n),
        "temperature": np.random.normal(40, 4, n)
    })

    # Inject anomalies
    anomaly_indices = np.random.choice(n, 20)
    data.loc[anomaly_indices, "temperature"] += np.random.normal(20, 5, 20)
    data.loc[anomaly_indices, "voltage"] -= np.random.normal(50, 10, 20)

    os.makedirs("data", exist_ok=True)
    data.to_csv(output_path, index=False)

    print("Data generated at:", output_path)