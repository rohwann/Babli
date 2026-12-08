import streamlit as st

st.set_page_config(
    page_title="For My Girl ❤️",
    page_icon="❤️",
    layout="wide"
)

st.title("A Little Surprise For You ❤️")

st.write("Someone special made this little world just for you.")

if st.button("Open Your Surprise 💗"):
    st.success("You are my favourite person! ❤️")