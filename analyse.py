


import pandas as pd
from main import diagnose_cell

df = pd.read_csv("network_data.csv")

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

print(df[["cell_id", "diagnosis"]])
df.to_csv("network_report.csv", index=False)

print("Network report exported successfully!")
