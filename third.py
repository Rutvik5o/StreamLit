import streamlit as st
import time

st.title("Hello welcome to title")

st.subheader("welcome to sub header")

st.text("Welcome to ur first text")

st.write("WElcome to here to write")


chai = st.selectbox("Your fav chai?", ["-- Select --", "Masala Chai", "Lemon Tea", "Adrak Chai", "Kesar Chai"])

if chai != "-- Select --":
    st.write("You selected ->", chai)


age = st.slider("Select age", 1, 100)
name = st.text_input("Enter your name")
salary = st.number_input("Select salry:")
if name and salary > 0:
    st.write(f"Name: {name}")
    st.write(f"Salary: {salary}")
    st.write(f"Age: {age}")
else:
    st.info("Please fill out all fields to see the result.")

show_data = st.checkbox("Show Data")
if show_data:
    
    with st.spinner("Loading..."):
        st.write("✅ Checkbox is checked! Displaying data below...")
        time.sleep(2)
    
    st.dataframe({"Name": ["A", "B", "C"], "Score": [90, 80, 70]})
else:
    st.write("❌ Checkbox not selected.")

