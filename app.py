import streamlit as st


st.title("My First StreamLit App")
st.header("welcome to here")

st.write("this is my first interactive web app built using stramlit")

nae = st.text_input("Enter the name->")

if st.button("Say hello"):
    st.success(f"Hello, {nae}! Welcome to Streamlit 😊")