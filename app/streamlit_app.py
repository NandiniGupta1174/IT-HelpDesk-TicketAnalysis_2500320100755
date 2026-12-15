"""Interactive help-desk KPI dashboard. Run: streamlit run app/streamlit_app.py"""
from pathlib import Path
import sys
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
DATA = ROOT / "data" / "clean" / "tickets_clean.csv"

st.set_page_config(page_title="IT Help-Desk Analytics", layout="wide")
st.title("IT Help-Desk Ticket Analysis")
st.caption("Data source: reproducible synthetic dataset generated in data/raw/tickets.csv; not live service-desk data.")
if not DATA.exists():
    st.warning("Clean data not found. Run: python src/01_generate_data.py && python src/02_clean_data.py")
    st.stop()
df = pd.read_csv(DATA, parse_dates=["created_at", "resolved_at"])
df["created_date"] = pd.to_datetime(df["created_at"], errors="coerce").dt.date
st.sidebar.header("Filters")
priorities = st.sidebar.multiselect("Priority", sorted(df["priority"].dropna().unique()), default=sorted(df["priority"].dropna().unique()))
categories = st.sidebar.multiselect("Category", sorted(df["category"].dropna().unique()), default=sorted(df["category"].dropna().unique()))
statuses = st.sidebar.multiselect("Status", sorted(df["status"].dropna().unique()), default=sorted(df["status"].dropna().unique()))
filtered = df[df["priority"].isin(priorities) & df["category"].isin(categories) & df["status"].isin(statuses)].copy()
resolved = filtered[filtered["resolution_hours"].notna()]
sla = filtered["sla_breached"].dropna().astype(bool)
c1,c2,c3,c4 = st.columns(4)
c1.metric("Tickets", f"{filtered['ticket_id'].nunique():,}")
c2.metric("Avg resolution (hrs)", f"{resolved['resolution_hours'].mean():.1f}" if len(resolved) else "N/A")
c3.metric("SLA breach", f"{sla.mean()*100:.1f}%" if len(sla) else "N/A")
c4.metric("Reopened", f"{(filtered['reopen_count']>0).sum():,}")
left,right = st.columns(2)
with left:
    st.subheader("Tickets by priority")
    st.bar_chart(filtered.groupby("priority")["ticket_id"].nunique())
with right:
    st.subheader("Tickets by category")
    st.bar_chart(filtered.groupby("category")["ticket_id"].nunique())
st.subheader("Resolution time by priority")
st.bar_chart(resolved.groupby("priority")["resolution_hours"].mean())
st.subheader("Ticket detail")
st.dataframe(filtered.sort_values("created_at", ascending=False), use_container_width=True)
