import streamlit as st

st.title("Test Application")
st.write("This is a simple test to verify Streamlit is working")

st.sidebar.success("Test application is running!")

if st.button("Click me"):
    st.success("Button clicked!")