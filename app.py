import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(page_title="Diabetes Analysis Dashboard", page_icon="🩺", layout="wide")

st.title("🩺 Diabetes Data Analysis Dashboard")

df = pd.read_csv("diabetes_dataset.csv")

st.subheader("Dataset Overview")
st.dataframe(df.head())

st.subheader("Statistical Summary")
st.write(df.describe())

st.subheader("Average Diabetes Rate by Age")
st.bar_chart(df.groupby("Age")["Diabetes"].mean())

st.subheader("Average Glucose by BMI")
st.line_chart(df.groupby("BMI")["Glucose"].mean())

st.subheader("Run Custom SQL Query")
conn = sqlite3.connect(":memory:")
df.to_sql("diabetes_data", conn, index=False, if_exists="replace")

query = st.text_area("Enter SQL Query (e.g., SELECT * FROM diabetes_data LIMIT 5):")
if st.button("Execute"):
    try:
        result = pd.read_sql_query(query, conn)
        st.dataframe(result)
    except Exception as e:
        st.error(f"Error: {e}")
