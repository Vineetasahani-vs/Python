import streamlit as st
import plotly.express as px
import pandas as pd

df = pd.read_csv(r"C:\Users\vinee\Downloads\uber_data.csv")

st.header("🚗 Trip Type Analysis")

fig = px.pie(df, names='trip_type', title="Ride Type Share")
st.plotly_chart(fig)

fig2 = px.bar(df, x='trip_type', y='fare_amount', 
              title="Revenue by Trip Type",
              color='trip_type')
st.plotly_chart(fig2)