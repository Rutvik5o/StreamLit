import streamlit as st
import pandas as pd

st.title("CSV to DataFrame")


x = st.file_uploaderuploaded_file = st.file_uploader("Choose a file", type=["csv", "txt", "png", "jpg"])


if x is not None:
    try:
        df = pd.read_csv(x)
        st.write("Preview of your data:")
        st.dataframe(df)
    except Exception as e:
        st.error("Errror->",e)


add_masala = st.checkbox("Need Chai?")

if add_masala:
    st.write("Chai added Succesfully")


typ = ["Milk","water","honey","kesar"]

tea_type = st.radio("Pick you chai base:",typ)
st.write("You selected->",tea_type)


flv = ["--Select--","adrak","kesar","tulsi","bornvita"]

favlour = st.selectbox("Choose Flvaour-:",flv)

if favlour !="--Select--":
    st.write("Selected:",favlour)


sugar = st.slider('Sugar level:',0,5,0)
#start,end,default value on web
st.write("Sugar level:",sugar)

cup = st.number_input("how many cup",min_value=1,max_value=10,step=1)
st.write("selected cup->",cup)


name = st.text_input("enter your name")
if name:
    st.write(f"welcome {name} you chai on table")

dob = st.date_input("Select your date of birht")
st.write(f"Selected Date->",dob)