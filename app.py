import pandas as pd
import streamlit as st
import plotly.express as px


st.set_page_config(
    page_title="SmartFactory AI Monitor",
    layout="wide"
)

st.title("🏭 SmartFactory AI Monitor")
st.markdown("Predictive Maintenance & Anomaly Detection Dashboard")


@st.cache_data
def load_data():
    df = pd.read_csv("data/sensor_data_with_predictions.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df


df = load_data()

st.sidebar.header("Filters")

machine_selection = st.sidebar.selectbox(
    "Select machine",
    options=sorted(df["machine_id"].unique())
)

filtered_df = df[df["machine_id"] == machine_selection].copy()

total_records = len(filtered_df)
total_anomalies = int(filtered_df["predicted_anomaly"].sum())
anomaly_rate = round((total_anomalies / total_records) * 100, 2)

health_score = max(0, round(100 - anomaly_rate * 4, 1))

avg_temperature = round(filtered_df["temperature"].mean(), 2)
avg_vibration = round(filtered_df["vibration"].mean(), 3)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", total_records)
col2.metric("Detected Anomalies", total_anomalies)
col3.metric("Anomaly Rate", f"{anomaly_rate}%")
col4.metric("Machine Health Score", f"{health_score}/100")

st.markdown("---")

st.subheader("Machine Sensor Trends")

fig_temp = px.line(
    filtered_df,
    x="timestamp",
    y="temperature",
    title="Temperature Over Time"
)

anomaly_points = filtered_df[filtered_df["predicted_anomaly"] == 1]

fig_temp.add_scatter(
    x=anomaly_points["timestamp"],
    y=anomaly_points["temperature"],
    mode="markers",
    name="Detected anomalies",
    marker=dict(size=7, color="red")
)

st.plotly_chart(fig_temp, use_container_width=True)

fig_vibration = px.line(
    filtered_df,
    x="timestamp",
    y="vibration",
    title="Vibration Over Time"
)

fig_vibration.add_scatter(
    x=anomaly_points["timestamp"],
    y=anomaly_points["vibration"],
    mode="markers",
    name="Detected anomalies",
    marker=dict(size=7, color="red")
)

st.plotly_chart(fig_vibration, use_container_width=True)

st.markdown("---")

st.subheader("Anomaly Detection View")

fig_anomaly = px.scatter(
    filtered_df,
    x="temperature",
    y="vibration",
    color="predicted_anomaly",
    hover_data=["timestamp", "machine_id", "pressure", "rpm", "energy_usage"],
    title="Temperature vs Vibration"
)

st.plotly_chart(fig_anomaly, use_container_width=True)

st.markdown("---")

st.subheader("🚨 Detected Anomalies")

anomalies_df = filtered_df[filtered_df["predicted_anomaly"] == 1]

st.dataframe(
    anomalies_df.head(50),
    use_container_width=True
)