
import streamlit as st
import pandas as pd

st.title("Student Data Analysis Dashboard")

df = pd.read_csv("./data/dim_student.csv")

st.subheader("Student Dataset")
st.dataframe(df)

st.write("Total Records:", len(df))
st.write("Total Columns:", len(df.columns))