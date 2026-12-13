import streamlit as st

import pandas as pd


st.title("Chai Salse DashBoard")


file = st.file_uploader("Upload your csv file",type=["csv"])

if file:
    df = pd.read_csv(file)
    st.subheader("Data PreView")
    st.dataframe(df)
    st.success("Data Upload Succsfully")


    if st.checkbox("Show Summary"):
        st.write(df.describe())

    if st.checkbox("Deep Showing"):
        citites = df["City"].unique()
        selected_cities = st.selectbox("Filter by Cities",citites)
        filter_data = df[df["City"] == selected_cities]
        st.write(filter_data)