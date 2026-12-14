



import streamlit as st
import pandas as pd
from main import diagnose_cell, recommend_action

st.set_page_config(
    page_title="Telecom Network Analyser",
    layout="wide"
)

st.title("Telecom Network Performance Analyser")
st.write("Developed by Arya Srinivas")


uploaded_file = st.file_uploader(
    "Upload Network Measurements",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

else:

    df = pd.read_csv("network_data.csv")

required_columns = [
    "cell_id",
    "sector",
    "frequency_mhz",
    "rsrp",
    "sinr",
    "prb",
    "throughput"
]

missing_columns = []

for column in required_columns:

    if column not in df.columns:

        missing_columns.append(column)

if missing_columns:

    st.error(
        f"Missing columns: {missing_columns}"
    )

    st.stop()


diagnoses = []

for index, row in df.iterrows():

    result = diagnose_cell(
        row["rsrp"],
        row["sinr"],
        row["prb"],
        row["throughput"]
    )

    diagnoses.append(result)

df["diagnosis"] = diagnoses
df["recommended_action"] = df["diagnosis"].apply(
    recommend_action
)

st.subheader("Network Measurements")
st.dataframe(df)

st.subheader("Network Performance Summary")

total = len(df)

healthy = len(df[df["diagnosis"] == "Healthy"])

flagged = total - healthy

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Cells", total)
col2.metric("Healthy Cells", healthy)
col3.metric("Flagged Cells", flagged)

col4.metric(
    "Average Throughput",
    f"{df['throughput'].mean():.1f} Mbps"
)

st.subheader("Frequency Band Analysis")

selected_band = st.selectbox(
    "Select a frequency band",
    ["All", 850, 1800, 2300]
)

if selected_band == "All":
    filtered_df = df

else:
    filtered_df = df[
        df["frequency_mhz"] == selected_band
    ]

st.dataframe(filtered_df)
st.subheader("Throughput by Cell")

st.bar_chart(
    filtered_df.set_index("cell_id")["throughput"]
)

st.subheader("PRB Utilisation by Cell")

st.bar_chart(
    filtered_df.set_index("cell_id")["prb"]
)
st.download_button(
    label="Download Network Report",
    data=filtered_df.to_csv(index=False),
    file_name="network_report.csv",
    mime="text/csv"
)
