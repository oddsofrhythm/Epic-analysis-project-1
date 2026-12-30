import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Clinic Operations Dashboard", layout="wide")

st.title("Clinic Operations Dashboard")

df = pd.read_csv("epic_clinic_data_month.csv")
department = st.sidebar.selectbox("Select a department", sorted(df["Department"].unique()))
dept_df = df[df["Department"] == department]

col1, col2, col3 = st.columns(3)
col1.metric("Patients", len(dept_df))
col2.metric("Average wait", f"{dept_df['Wait_Time_mins'].mean():.1f} min")
col3.metric("Average satisfaction", f"{dept_df['Satisfaction_Score'].mean():.1f}")

#plot 
fig = px.scatter(
    dept_df,
    x="Wait_Time_mins",
    y="Satisfaction_Score",
    hover_data=["Patient_ID", "Visit_Date"],
    title=f"Wait time vs satisfaction: {department}",
)
st.plotly_chart(fig)
st.write(dept_df.head())