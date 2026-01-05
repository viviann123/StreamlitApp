import numpy as np
import streamlit as st
print("hello")

st.text("Grade Picker")

option = st.selectbox(
    "What grade do you want?",
    ("A", "B", "C", "D", "E", "F"),
)

st.write("You selected:", option)
