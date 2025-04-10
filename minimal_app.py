import streamlit as st

st.set_page_config(
   page_title="Game Addiction Risk Predictor",
   page_icon="🎮",
   layout="wide",
   initial_sidebar_state="expanded",
)

st.title("Game Addiction Risk Predictor")
st.write("This is a minimal version to test connection issues")

st.sidebar.success("If you can see this, the application is working correctly!")

st.button("Click me")
