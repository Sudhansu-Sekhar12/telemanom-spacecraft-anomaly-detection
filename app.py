
from pathlib import Path
import json
import streamlit as st
import pandas as pd

ROOT = Path(__file__).parent

st.set_page_config(
    page_title="Spacecraft Anomaly Detection",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Spacecraft Telemetry Anomaly Detection")
st.caption("Telemanom | LSTM-based anomaly detection")

st.write(
    "Interactive dashboard for the completed Kaggle "
    "spacecraft telemetry anomaly-detection experiment."
)

st.header("Overall Model Performance")

c1, c2, c3 = st.columns(3)
c1.metric("Precision", "81.00%")
c2.metric("Recall", "77.14%")
c3.metric("F1 Score", "79.02%")

c1, c2, c3 = st.columns(3)
c1.metric("True Positives", 81)
c2.metric("False Positives", 19)
c3.metric("False Negatives", 24)

st.divider()

st.header("Channel Analysis")

channel_file = ROOT / "channel_summary.csv"

if channel_file.exists():
    channels = pd.read_csv(channel_file)
    st.dataframe(channels, use_container_width=True)
else:
    st.warning("Channel summary CSV not found.")

st.divider()

st.header("Detailed Error Analysis")

for filename in [
    "top_10_prediction_errors.csv",
    "top_10_false_positives.csv",
    "top_10_false_negatives.csv"
]:
    file_path = ROOT / filename

    if file_path.exists():
        with st.expander(filename.replace("_", " ").title()):
            st.dataframe(
                pd.read_csv(file_path),
                use_container_width=True
            )

st.divider()

st.header("Evaluation Graphs")

graphs = [
    "evaluation_metrics.png",
    "detection_counts.png",
    "prediction_error_distribution.png",
    "per_channel_errors.png"
]

for graph in graphs:
    graph_path = ROOT / graph

    if graph_path.exists():
        st.subheader(graph.replace("_", " ").replace(".png", "").title())
        st.image(str(graph_path), use_container_width=True)

st.divider()

st.header("Final Detection Results")

result_file = ROOT / "2026-12-11_07.53.37.csv"

if result_file.exists():
    results = pd.read_csv(result_file)
    st.dataframe(results, use_container_width=True)
else:
    st.info(
        "The detailed final results CSV has not yet been uploaded. "
        "The evaluation metrics and channel analysis are available above."
    )

summary_file = ROOT / "project_summary.json"

if summary_file.exists():
    with st.expander("Project Summary"):
        with open(summary_file, encoding="utf-8") as f:
            st.json(json.load(f))

st.divider()
st.caption("Telemanom Spacecraft Anomaly Detection | Kaggle Experiment")
