import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime
from simulator import generate_air_data

st.set_page_config(
    page_title="Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 IoT Air Quality Monitoring Dashboard")

aqi, temperature, humidity, status = generate_air_data()

col1, col2, col3, col4 = st.columns(4)

col1.metric("AQI", aqi)
col2.metric("Temperature", f"{temperature} °C")
col3.metric("Humidity", f"{humidity}%")
col4.metric("Status", status)

if status == "Good":
    st.success("✅ Air Quality is Good")
elif status == "Moderate":
    st.info("ℹ️ Air Quality is Moderate")
elif status == "Poor":
    st.warning("⚠️ Air Quality is Poor")
else:
    st.error("🚨 Hazardous Air Quality Detected")

record = {
    "Time": datetime.now(),
    "AQI": aqi,
    "Temperature": temperature,
    "Humidity": humidity,
    "Status": status
}

csv_file = "data/air_quality_log.csv"

if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)
else:
    df = pd.DataFrame()

df = pd.concat([df, pd.DataFrame([record])], ignore_index=True)

df.to_csv(csv_file, index=False)

st.divider()

st.subheader("📋 Recent Air Quality Records")
st.dataframe(df.tail(10), use_container_width=True)

# Charts

st.divider()

st.subheader("📈 AQI Trend")

fig1 = px.line(
    df,
    x="Time",
    y="AQI",
    markers=True,
    title="Air Quality Index Trend"
)

st.plotly_chart(fig1, use_container_width=True)

st.subheader("🌡 Temperature Trend")

fig2 = px.line(
    df,
    x="Time",
    y="Temperature",
    markers=True,
    title="Temperature Monitoring"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("💧 Humidity Trend")

fig3 = px.line(
    df,
    x="Time",
    y="Humidity",
    markers=True,
    title="Humidity Monitoring"
)

st.plotly_chart(fig3, use_container_width=True)