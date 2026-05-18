import os
import numpy as np
import pandas as pd


def generate_sensor_data(n_rows=10000, n_machines=5, random_state=42):
    np.random.seed(random_state)

    timestamps = pd.date_range(
        start="2026-01-01",
        periods=n_rows,
        freq="min"
    )

    machine_ids = np.random.choice(
        [f"MACHINE_{i}" for i in range(1, n_machines + 1)],
        size=n_rows
    )

    data = pd.DataFrame({
        "timestamp": timestamps,
        "machine_id": machine_ids,
        "temperature": np.random.normal(70, 5, n_rows),
        "vibration": np.random.normal(0.35, 0.08, n_rows),
        "pressure": np.random.normal(30, 3, n_rows),
        "rpm": np.random.normal(1500, 120, n_rows),
        "energy_usage": np.random.normal(55, 8, n_rows)
    })

    anomaly_indices = np.random.choice(
        data.index,
        size=int(n_rows * 0.05),
        replace=False
    )

    data["is_anomaly"] = 0

    data.loc[anomaly_indices, "temperature"] += np.random.normal(8, 4, len(anomaly_indices))
    data.loc[anomaly_indices, "vibration"] += np.random.normal(0.18, 0.08, len(anomaly_indices))
    data.loc[anomaly_indices, "pressure"] += np.random.normal(5, 2, len(anomaly_indices))
    data.loc[anomaly_indices, "rpm"] -= np.random.normal(140, 70, len(anomaly_indices))
    data.loc[anomaly_indices, "energy_usage"] += np.random.normal(10, 5, len(anomaly_indices))

    data.loc[anomaly_indices, "is_anomaly"] = 1

    return data


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)

    df = generate_sensor_data()
    output_path = "data/sensor_data.csv"
    df.to_csv(output_path, index=False)

    print(f"Sensor data saved to: {output_path}")
    print(df.head())
    print(f"Rows: {len(df)}")
    print(f"Anomalies: {df['is_anomaly'].sum()}")