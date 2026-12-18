
import streamlit as st
import pandas as pd
from pathlib import Path

st.title("Student Data Analysis Dashboard")

# Locate the dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "dim_student.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

st.subheader("Student Dataset")
st.dataframe(df)

# Display basic information
st.write("Total Records:", len(df))
st.write("Total Columns:", len(df.columns))
