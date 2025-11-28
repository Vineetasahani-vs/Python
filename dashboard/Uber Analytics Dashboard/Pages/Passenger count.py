import streamlit as st
import plotly.express as px
import pandas as pd

df = pd.read_csv(r"C:\Users\vinee\Downloads\uber_data.csv")

st.header("🧑‍🦰 Passenger Count Analysis")

fig = px.bar(df, x="passenger_count", title="Rides per Passenger Count")
st.plotly_chart(fig)

fig2 = px.pie(df, names="passenger_count", title="Passenger Count Distribution")
st.plotly_chart(fig2)