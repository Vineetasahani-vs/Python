import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------- CUSTOM CSS --------------------------
st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: 700;
    color: #ffffff;
    text-align: center;
    padding: 12px;
    background: linear-gradient(90deg, #ff6a00, #ee0979);
    border-radius: 12px;
}

.card {
    background: #ffffff;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.15);
    margin-bottom: 20px;
}

.metric-label {
    font-size: 18px;
    color: #555;
}

.metric-value {
    font-size: 32px;
    font-weight: bold;
    color: #000;
}
</style>
""", unsafe_allow_html=True)

# ------------------------- TITLE --------------------------
st.markdown("<div class='main-title'>📅 UBER RIDE ANALYSIS BY DATE</div>", unsafe_allow_html=True)

# ------------------------- READ DATA --------------------------
df = pd.read_csv(r"C:\Users\vinee\Downloads\uber_data.csv")

# FIX: Convert correct column
df['date'] = pd.to_datetime(df['pickup_datetime']).dt.date

# Extract pickup time
df['Pickup_Time'] = pd.to_datetime(df['pickup_datetime']).dt.time

# ------------------------- DATE SELECTION CARD --------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
selected = st.date_input("📌 Select Date to Analyze", df['date'].min())
st.markdown("</div>", unsafe_allow_html=True)

filtered = df[df['date'] == selected]

# ------------------------- METRIC CARDS --------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("<div class='card'><div class='metric-label'>Total Rides</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='metric-value'>{len(filtered)}</div></div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='card'><div class='metric-label'>Avg Fare (₹)</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='metric-value'>{round(filtered['fare_amount'].mean(),2)}</div></div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='card'><div class='metric-label'>Avg Distance (km)</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='metric-value'>{round(filtered['trip_distance'].mean(),2)}</div></div>", unsafe_allow_html=True)

# ------------------------- LINE CHART --------------------------
st.write("### ⏰ Ride Frequency by Pickup Time")
fig = px.line(filtered, x="Pickup_Time", title="Ride Trend by Time", markers=True)
st.plotly_chart(fig, use_container_width=True)