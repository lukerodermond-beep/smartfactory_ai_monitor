import os
import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report, confusion_matrix


FEATURES = [
    "temperature",
    "vibration",
    "pressure",
    "rpm",
    "energy_usage"
]


def train_anomaly_model(data_path="data/sensor_data.csv"):
    df = pd.read_csv(data_path)

    X = df[FEATURES]
    y_true = df["is_anomaly"]

    model = IsolationForest(
        n_estimators=200,
        contamination=0.05,
        random_state=42
    )

    model.fit(X)

    predictions = model.predict(X)
    df["predicted_anomaly"] = [1 if pred == -1 else 0 for pred in predictions]

    print("Confusion Matrix:")
    print(confusion_matrix(y_true, df["predicted_anomaly"]))

    print("\nClassification Report:")
    print(classification_report(y_true, df["predicted_anomaly"]))

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/isolation_forest_model.joblib")

    df.to_csv("data/sensor_data_with_predictions.csv", index=False)

    print("\nModel saved to: models/isolation_forest_model.joblib")
    print("Predictions saved to: data/sensor_data_with_predictions.csv")


if __name__ == "__main__":
    train_anomaly_model()