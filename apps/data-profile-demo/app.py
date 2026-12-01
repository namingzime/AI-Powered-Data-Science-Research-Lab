"""Profile two built-in examples with a shared lab page shell."""

from pathlib import Path
import sys

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab_ui import start_lab

start_lab("Data Profile", "Spot missing values and repeated records before summarizing a dataset.")

scenario = st.radio("Sample dataset", ["Clean baseline", "Quality stress test"], horizontal=True)
data = pd.DataFrame({
    "sector": ["North", "South", "North", "West", "South", "West"],
    "score": [72, 85, 91, 66, 78, 88],
    "observations": [12, 18, 15, 9, 14, 20],
})
if scenario == "Quality stress test":
    data = data.astype({"score": "Float64", "observations": "Int64"})
    data.loc[1, "score"] = pd.NA
    data.loc[4, "observations"] = pd.NA
    data = pd.concat([data, data.iloc[[2]]], ignore_index=True)

flagged = data.isna().any(axis=1) | data.duplicated(keep=False)
rows, missing, repeated = st.columns(3)
rows.metric("Rows", len(data))
missing.metric("Missing cells", int(data.isna().sum().sum()))
repeated.metric("Rows in duplicate groups", int(data.duplicated(keep=False).sum()))

with st.container():
    only_flagged = st.checkbox("Show flagged rows only")
    visible = data.loc[flagged] if only_flagged else data
    if visible.empty:
        st.info("No rows are flagged in this sample.")
    else:
        st.dataframe(visible, width="stretch")
    st.caption("Missing values and full-row duplicates are computed on the selected dataset.")

with st.expander("Numeric summary and sector counts"):
    left, right = st.columns(2)
    left.dataframe(data.select_dtypes(include="number").describe(), width="stretch")
    right.bar_chart(data["sector"].value_counts(), color="#c6a9ff")
