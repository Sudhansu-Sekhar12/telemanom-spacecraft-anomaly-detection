
from pathlib import Path
import json
import streamlit as st
import pandas as pd

ROOT = Path(__file__).parent
RESULTS = ROOT / "results_full"

st.set_page_config(
    page_title="Spacecraft Anomaly Detection",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Spacecraft Telemetry Anomaly Detection")
st.caption("Telemanom — LSTM-based anomaly detection dashboard")

st.markdown("""
This dashboard presents the completed Kaggle experiment,
including model evaluation, anomaly-detection results,
channel analysis and performance graphs.
""")

# Evaluation metrics from the completed experiment
st.subheader("Overall Model Performance")

c1, c2, c3 = st.columns(3)
c1.metric("Precision", "81.00%")
c2.metric("Recall", "77.14%")
c3.metric("F1 Score", "79.02%")

c4, c5, c6 = st.columns(3)
c4.metric("True Positives", 81)
c5.metric("False Positives", 19)
c6.metric("False Negatives", 24)

st.divider()

# Load final results
st.subheader("Final Detection Results")

result_file = RESULTS / "2026-12-11_07.53.37.csv"

if result_file.exists():
    df = pd.read_csv(result_file)
    st.write(f"Total result rows: {len(df)}")
    st.dataframe(df, use_container_width=True)
else:
    st.warning(
        "Final results CSV not found. "
        "Please check results_full/2026-12-11_07.53.37.csv"
    )

st.divider()

# Load channel analysis
st.subheader("Channel Analysis")

channel_file = RESULTS / "analysis" / "channel_summary.csv"

if channel_file.exists():
    channel_df = pd.read_csv(channel_file)
    st.dataframe(channel_df, use_container_width=True)
else:
    st.info("Channel summary CSV is not available yet.")

st.divider()

# Display saved graphs
st.subheader("Evaluation Graphs")

graphs_folder = RESULTS / "graphs"

if graphs_folder.exists():
    graph_files = sorted(graphs_folder.glob("*.png"))

    if graph_files:
        for graph in graph_files:
            st.markdown(f"**{graph.stem.replace('_', ' ').title()}**")
            st.image(str(graph), use_container_width=True)
    else:
        st.info("No PNG graphs found.")
else:
    st.info("Graphs folder is not available.")

# Project summary
summary_file = RESULTS / "project_summary.json"

if summary_file.exists():
    with st.expander("View project summary"):
        with open(summary_file, "r", encoding="utf-8") as f:
            summary = json.load(f)
        st.json(summary)

st.divider()
st.caption("Telemanom Spacecraft Anomaly Detection | Kaggle experiment")
