import streamlit as st
from PIL import Image
from io import BytesIO
import requests


if "masala_chai" not in st.session_state:
    st.session_state.masala_chai = 0

if "coffee" not in st.session_state:
    st.session_state.coffee = 0

st.title("Chai Taste Poll")

col1,col2 = st.columns(2)


with col1:
    st.header("Masala Chai")

    url = "https://images.pexels.com/photos/32421887/pexels-photo-32421887.jpeg"
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))

    img_resized = img.resize((200,300))

    st.image(img_resized)

    if  st.button("Vote Masala Chai"):
        st.session_state.masala_chai += 1
        st.success("Thanks for voting chai")

    st.write(f"total votes->  {st.session_state.masala_chai}")

    if st.session_state.masala_chai > 5:
        with st.expander("Expand to see Instructions"):
            st.write("""
1.Boil water with tea leaves\n
2.Add Milk & Spices\n
3.Serve Hot
                     """)


with col2:
    st.header("Cappucino Coffe")

    url = "https://images.pexels.com/photos/2396220/pexels-photo-2396220.jpeg"
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))

    img_resized = img.resize((200,300))

    st.image(img_resized)
    if st.button("Vote coffee"):
        st.session_state.coffee += 1
        st.success("Thanks for voting coffee")

    st.write(f"total votes->  {st.session_state.coffee}")

    if st.session_state.coffee > 5:
        with st.expander("Expand to see Instructions"):
            st.write("""
1.Boil water with coffee beans\n
2.Add Milk \n
3.Serve Hot
                     """)




name = st.sidebar.text_input("Enter your name:")

complement = st.sidebar.selectbox("Choose your complement",["--Select--","Coffe","Chai"])

if complement != "--Select--":
    st.sidebar.write(f"Thank {name} for choosing {complement}")



st.markdown("### Welcome to chai App")
st.markdown('> BlockQuote is here')




