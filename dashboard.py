import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="GreenGuard Live Dashboard", layout="wide")

st.title("🌍 GreenGuard - Live Air Risk Intelligence")

refresh_interval = 10  # seconds

# Initialize counter
if "counter" not in st.session_state:
    st.session_state.counter = 0

# Create placeholders
status_placeholder = st.empty()
ranking_placeholder = st.empty()
chart_placeholder = st.empty()
alerts_placeholder = st.empty()

while True:
    try:
        st.session_state.counter += 1

        # ---------------- STATUS PANEL ----------------
        with status_placeholder.container():
            col1, col2, col3 = st.columns(3)
            col1.metric("System Status", "🟢 LIVE")
            col2.metric("Last Update", time.strftime("%H:%M:%S"))
            col3.metric("Refresh Count", st.session_state.counter)

        # ---------------- LOAD DATA ----------------
        ranking = pd.read_csv("city_ranking.csv")
        output = pd.read_csv("output.csv")

        ranking = ranking[ranking["diff"] == 1]
        output = output[output["diff"] == 1]

        # ---------------- RANKING TABLE ----------------
        with ranking_placeholder.container():
            st.subheader("🏆 City Risk Ranking")

            styled_df = (
                ranking.sort_values("risk_index", ascending=False)
                .style
                .background_gradient(subset=["risk_index"], cmap="Reds")
                .set_properties(**{"color": "white"})
            )

            st.dataframe(styled_df, width="stretch")

        # ---------------- BAR CHART ----------------
        with chart_placeholder.container():
            st.subheader("📊 Average PM2.5 by City")
            st.bar_chart(
                ranking.set_index("city")["avg_pm25"]
            )

        # ---------------- SEVERE ALERTS ----------------
        with alerts_placeholder.container():
            st.subheader("🚨 Severe Alerts")
            severe = output[output["level"] == "SEVERE"]
            st.dataframe(severe, width="stretch")

    except Exception as e:
           st.error(f"Error: {e}")

    time.sleep(refresh_interval)
