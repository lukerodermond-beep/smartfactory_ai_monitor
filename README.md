# SmartFactory AI Monitor

End-to-end predictive maintenance and anomaly detection system for industrial machine monitoring.

This project simulates industrial IoT sensor data, detects anomalies using machine learning, and visualizes machine health metrics in an interactive Streamlit dashboard.

---

## Project Overview

The goal of this project is to demonstrate how machine learning and data engineering techniques can be used to monitor industrial equipment and detect abnormal machine behavior.

The system includes:

- Simulated IoT sensor data generation
- Anomaly detection using Isolation Forest
- Data preprocessing and feature handling
- Interactive monitoring dashboard
- Machine health scoring
- Predictive maintenance visualization

---

## Dashboard Preview

### Main Dashboard

![Dashboard Overview](screenshots/dashboard_overview.png)

### Anomaly Detection

![Anomaly Detection](screenshots/anomaly_detection.png)

### Anomaly Table

![Anomaly Table](screenshots/anomaly_table.png)

---

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Joblib

---

## Dashboard Features

### KPI Monitoring

The dashboard displays:

- Total sensor records
- Detected anomalies
- Anomaly rate
- Machine health score

### Sensor Monitoring

Interactive visualizations for:

- Temperature trends
- Vibration trends
- Machine anomaly patterns

### Anomaly Detection

Detected anomalies are highlighted directly inside the dashboard and visualized in scatter plots and tables.

---

## Project Structure

```bash
smartfactory_ai_monitor/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   ├── sensor_data.csv
│   └── sensor_data_with_predictions.csv
│
├── models/
│   └── isolation_forest_model.joblib
│
├── screenshots/
│   ├── dashboard_overview.png
│   ├── anomaly_detection.png
│   └── anomaly_table.png
│
└── src/
    ├── simulate_data.py
    ├── train_model.py
    └── utils.py
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Generate synthetic sensor data:

```bash
python src/simulate_data.py
```

Train the anomaly detection model:

```bash
python src/train_model.py
```

Launch the Streamlit dashboard:

```bash
streamlit run app.py
```

---

## Example Use Cases

- Predictive maintenance
- Industrial IoT monitoring
- Machine anomaly detection
- Manufacturing analytics
- Smart factory systems

---

## Future Improvements

Potential future extensions include:

- Real-time streaming data pipelines
- Docker deployment
- Cloud integration
- Multiple anomaly detection models
- Time-series forecasting
- Live API integration

---

## Author

Luke Rodermond