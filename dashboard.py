import streamlit as st
import pandas as pd

df = pd.read_csv("data/student_data.csv")

df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Average"] = df["Total"] / 3

st.title("Student Performance Dashboard")

st.dataframe(df)

st.bar_chart(df[["Math", "Science", "English"]])

st.line_chart(df["Average"])