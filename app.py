import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="5G KPI Anomaly Dashboard", layout="wide")
st.title("📡 5G Cell KPI Anomaly Dashboard")
st.caption("Simulated data: 20 cells, 14 days, hourly KPIs")

@st.cache_data
def load_data():
    return pd.read_csv("kpi_with_alarms.csv", parse_dates=["timestamp"])

df = load_data()

cell = st.sidebar.selectbox("Select cell", sorted(df["cell_id"].unique()))
d = df[df["cell_id"] == cell]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Avg PRB util (%)", f"{d['prb_util_pct'].mean():.1f}")
col2.metric("Avg DL throughput (Mbps)", f"{d['dl_throughput_mbps'].mean():.1f}")
col3.metric("Avg drop rate (%)", f"{d['erab_drop_rate_pct'].mean():.2f}")
col4.metric("IsolationForest alarms", int(d["if_alarm"].sum()))

kpi = st.sidebar.selectbox("KPI", ["dl_throughput_mbps", "prb_util_pct", "active_users", "rrc_setup_sr_pct", "erab_drop_rate_pct"])
method = st.sidebar.radio("Detection method", ["if_alarm", "rz_alarm", "rule_alarm_v2"])

fig = px.line(d, x="timestamp", y=kpi, title=f"{cell}: {kpi}")
alarms = d[d[method]]
fig.add_scatter(x=alarms["timestamp"], y=alarms[kpi], mode="markers",
                marker=dict(color="red", size=8), name="Alarm")
st.plotly_chart(fig)

with st.expander("Show raw data"):
    st.dataframe(d)

st.subheader("Detection method comparison (all cells)")
summary = pd.read_csv("method_comparison.csv")
st.dataframe(summary, hide_index=True)
st.caption("Evaluated against injected ground-truth anomalies in simulated data.")