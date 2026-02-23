import streamlit as st
import requests
import pandas as pd
import time
from datetime import datetime

st.set_page_config(page_title="GreenGuard Live", layout="wide")

st.title("🌍 GreenGuard - Live Air Quality Risk Monitor")

API_URL = "https://api.waqi.info/feed/delhi/?token=demo"

def fetch_data():
    try:
        response = requests.get(API_URL)
        data = response.json()
        pm25 = data["data"]["iaqi"]["pm25"]["v"]
        return pm25
    except:
        return None

if "history" not in st.session_state:
    st.session_state.history = []

pm25 = fetch_data()

if pm25:
    st.session_state.history.append(pm25)

df = pd.DataFrame(st.session_state.history, columns=["pm25"])

if not df.empty:
    df["rolling_avg"] = df["pm25"].rolling(5).mean()
    df["risk_index"] = df["rolling_avg"] * 0.6

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Live PM2.5 Trend")
        st.line_chart(df["pm25"])

    with col2:
        st.subheader("⚠ Risk Index")
        st.metric("Current Risk Index", round(df["risk_index"].iloc[-1], 2))

    st.subheader("📋 Data Table")
    st.dataframe(df.tail(10), width="stretch")

else:
    st.warning("Waiting for data...")

st.caption(f"Last Updated: {datetime.now().strftime('%H:%M:%S')}")

time.sleep(10)
st.rerun()
