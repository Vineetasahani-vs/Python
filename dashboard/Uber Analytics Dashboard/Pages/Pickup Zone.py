import streamlit as st
import plotly.express as px
import pandas as pd

df = pd.read_csv(r"C:\Users\vinee\Downloads\uber_data.csv")

st.header("📍 Pickup Zone Analysis")

fig1 = px.scatter_mapbox(df,
                         lat="pickup_latitude",
                         lon="pickup_longitude",
                         zoom=9,
                         title="Pickup Hotspots",
                         height=600)
fig1.update_layout(mapbox_style="open-street-map")
st.plotly_chart(fig1)

fig2 = px.bar(df['pickup_zone'].value_counts().head(10),
              title="Top 10 Pickup Zones")
st.plotly_chart(fig2)