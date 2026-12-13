import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
    'Sales': [10, 20, 15, 30, 25]
})

st.title("📈 Sales Chart")

uploaded_file = st.file_uploader("Choose a file", type=["csv", "txt", "png", "jpg"])


if uploaded_file is not None:
    st.success("File Uploaded Succesfully")

    st.write("**FileName:**",uploaded_file.name)
    st.write("**File Type:**",uploaded_file.type)


    if st.button("Click here to download"):
        st.info("Download feature is coming soon")
plt.plot(df['Day'], df['Sales'])


st.pyplot(plt)
