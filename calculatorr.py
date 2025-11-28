
from pandas import options
import streamlit as st

st.title("calculator")
#st.subheader("basic calculation")
st.markdown("our calculator perform basic calculation")

c1,c2 = st.columns(2)
fnum = c1.number_input("enter the first number",value=0)
snum = c2.number_input("enter the second number",value=0)

option=["addition","subtraction","multiplication","division"]
choice = st.radio('selection an operation',options)

button = st.button("calculate")

result=0
if button:
    if choice == "Addition":
        result=fnum + snum
    if choice == "Subtraction":
        result = fnum - snum
    if choice == "Multiplication":
        result = fnum * snum
    if choice == "Division":
        result= fnum / fnum
st.warning(f"result is{result}")
st.balloons()
