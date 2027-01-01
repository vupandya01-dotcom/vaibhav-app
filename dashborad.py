import streamlit as st
st.title("Dashboard Application 🚀🚀🚀")
st.write("Welcome to the Dashboard Application! This application allows you to visualize and analyze data in an interactive way. You can explore various datasets, create charts, and gain insights from the data.")

st.write("Please enter your name below to get started:")
name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}! Welcome to the Dashboard Application. Let's explore the data together!")