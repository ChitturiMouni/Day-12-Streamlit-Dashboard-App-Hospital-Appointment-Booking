import json
from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).parent
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
DATA_PATH = ROOT / CONFIG["data_file"]

st.set_page_config(page_title="Hospital Appointment Dashboard", page_icon="🏥", layout="wide")
st.title("🏥 Hospital Appointment Booking Dashboard")
st.caption("Interactive analysis of synthetic historical appointment and billing records.")

@st.cache_data
def load_data(path):
    df = pd.read_csv(path, parse_dates=["appointment_date"])
    required = {"appointment_id", "appointment_date", "department", "status", "booking_channel", "appointment_fee"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")
    if df.empty:
        raise ValueError("The dataset contains no records.")
    df["appointment_fee"] = pd.to_numeric(df["appointment_fee"], errors="coerce")
    df = df.dropna(subset=["appointment_date", "department", "status", "appointment_fee"])
    if (df["appointment_fee"] < 0).any():
        raise ValueError("Appointment fees cannot be negative.")
    return df

try:
    data = load_data(DATA_PATH)
except (OSError, ValueError, pd.errors.ParserError) as exc:
    st.error(f"Unable to load valid appointment data: {exc}")
    st.stop()

st.sidebar.header("Dashboard filters")
min_date, max_date = data["appointment_date"].min().date(), data["appointment_date"].max().date()
date_range = st.sidebar.date_input("Appointment date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
departments = st.sidebar.multiselect("Department", sorted(data["department"].unique()), default=sorted(data["department"].unique()))
statuses = st.sidebar.multiselect("Appointment status", sorted(data["status"].unique()), default=sorted(data["status"].unique()))

filtered = data.copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = date_range
    filtered = filtered[filtered["appointment_date"].dt.date.between(start, end)]
filtered = filtered[filtered["department"].isin(departments) & filtered["status"].isin(statuses)]

if filtered.empty:
    st.warning("No appointments match the selected filters. Adjust the filters to see results.")
    st.stop()

completed = filtered[filtered["status"].str.lower() == "completed"]
revenue = completed["appointment_fee"].sum()
completion_rate = len(completed) / len(filtered) * 100

c1, c2, c3, c4 = st.columns(4)
c1.metric("Appointments", f"{len(filtered):,}")
c2.metric("Completed appointments", f"{len(completed):,}")
c3.metric("Illustrative realized revenue", f"₹{revenue:,.0f}")
c4.metric("Completion rate", f"{completion_rate:.1f}%")

left, right = st.columns(2)
with left:
    st.subheader("Monthly appointment volume")
    monthly = filtered.assign(month=filtered["appointment_date"].dt.to_period("M").astype(str)).groupby("month").size()
    st.bar_chart(monthly)
with right:
    st.subheader("Monthly illustrative revenue")
    monthly_revenue = completed.assign(month=completed["appointment_date"].dt.to_period("M").astype(str)).groupby("month")["appointment_fee"].sum()
    st.line_chart(monthly_revenue)

left, right = st.columns(2)
with left:
    st.subheader("Appointments by department")
    st.bar_chart(filtered.groupby("department").size().sort_values(ascending=False))
with right:
    st.subheader("Booking channel mix")
    st.bar_chart(filtered.groupby("booking_channel").size())

st.subheader("Filtered appointment records")
st.dataframe(filtered.sort_values("appointment_date", ascending=False), width="stretch")
st.download_button("Download filtered data as CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_appointments.csv", "text/csv")
st.caption("Educational demonstration only. Dataset and revenue figures are synthetic, not real hospital records or audited financial results.")
