import streamlit as st 
import seaborn as sns
import plotly.express as px
import pandas as pd

df= pd.read_csv("car_crash.csv")
df.head()

st.markdown('<h4 style="text-align:center; color:white; background-color:maroon;">'\
             'Car Crash Analysis</h4>', unsafe_allow_html=True)


st.set_page_config(layout="wide", page_title="Car Crash Dashboard")

# Load Data
df = pd.read_csv("car_crash.csv")
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month_name()
df['hour'] = pd.to_datetime(df['time'], format='%H:%M').dt.hour

st.title("🚗 Car Crash Data Dashboard")

# 1
st.subheader("1️⃣ Crashes Per Month")
fig1 = px.bar(df, x="month", title="Total Car Crashes Per Month")
st.plotly_chart(fig1, use_container_width=True)

# 2
st.subheader("2️⃣ Crash Distribution by Weather")
fig2 = px.pie(df, names="weather", title="Weather Conditions")
st.plotly_chart(fig2, use_container_width=True)

# 3
st.subheader("3️⃣ Injuries & Fatalities by State")
fig3 = px.bar(df, x="state", y=["injuries", "fatalities"], barmode="group")
st.plotly_chart(fig3, use_container_width=True)

# 4
st.subheader("4️⃣ Crashes by Time of Day (24 Hours)")
fig4 = px.histogram(df, x="hour", nbins=24)
st.plotly_chart(fig4, use_container_width=True)

# 5
st.subheader("5️⃣ Vehicle Type vs Injuries")
fig5 = px.scatter(df, x="vehicle_type", y="injuries",
                  size="num_vehicles", color="vehicle_type")
st.plotly_chart(fig5, use_container_width=True)

# 6
st.subheader("6️⃣ Alcohol & Speeding Influence")
fig6 = px.sunburst(df, path=["alcohol_involved","speeding"], values="injuries")
st.plotly_chart(fig6, use_container_width=True)