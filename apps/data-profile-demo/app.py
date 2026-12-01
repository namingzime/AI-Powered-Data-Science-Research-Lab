"""Standalone demo: profile synthetic tabular data only."""

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Data Profile Demo", page_icon="📊")
st.title("Data Profile Demo")
st.caption("App 1 of 2 · Synthetic example data only")

df = pd.DataFrame(
    {
        "category": ["A", "B", "A", "C", "B", "A"],
        "score": [72, 85, 91, 66, 78, 88],
        "count": [12, 18, 15, 9, 14, 20],
    }
)

st.subheader("Sample data")
st.dataframe(df, use_container_width=True)

left, middle, right = st.columns(3)
left.metric("Rows", len(df))
middle.metric("Columns", len(df.columns))
right.metric("Missing cells", int(df.isna().sum().sum()))

st.subheader("Numeric summary")
st.dataframe(df.select_dtypes(include="number").describe(), use_container_width=True)

st.subheader("Category counts")
st.bar_chart(df["category"].value_counts())
