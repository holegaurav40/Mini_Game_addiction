#!/usr/bin/env python3
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

st.title("Game Addiction Risk Predictor")
st.write("Welcome to the Game Addiction Risk Assessment tool - Direct Version")

with st.form("user_inputs"):
    st.subheader("Your Gaming Habits")
    daily_hours = st.slider("Average daily gaming hours", 0.0, 24.0, 2.0)
    gaming_days = st.slider("Days per week spent gaming", 0, 7, 3)
    impact_score = st.slider("Impact on daily life (1-10)", 1, 10, 3)
    
    submitted = st.form_submit_button("Calculate Risk")

if submitted:
    # Simple risk calculation
    risk_score = (daily_hours * gaming_days * impact_score) / (24 * 7 * 10) * 100
    
    st.subheader(f"Your addiction risk score: {risk_score:.1f}%")
    
    # Create gauge chart
    fig, ax = plt.subplots(figsize=(10, 5), subplot_kw={'projection': 'polar'})
    theta = np.linspace(0, 3/4 * np.pi, 100)
    
    # Background
    ax.plot(theta, [1]*len(theta), color='lightgray', linewidth=20, alpha=0.5)
    
    # Risk indicator
    score_theta = 3/4 * np.pi * (1 - risk_score/100)
    ax.plot([score_theta, score_theta], [0, 1], color='red', linewidth=5)
    
    # Gauge customization
    ax.set_theta_direction(-1)
    ax.set_theta_offset(np.pi/2)
    ax.set_rticks([])
    ax.set_xticks([])
    st.pyplot(fig)
    
    # Recommendations
    st.subheader("Recommendations")
    
    if risk_score < 30:
        st.success("Your gaming habits appear to be within healthy limits.")
        st.write("• Continue to maintain a good balance with other activities")
    elif risk_score < 60:
        st.warning("You may be developing some problematic gaming habits.")
        st.write("• Consider setting specific time limits for gaming")
        st.write("• Make sure to prioritize responsibilities and social activities")
    else:
        st.error("Your gaming habits show signs of potential addiction.")
        st.write("• Consider seeking professional advice about your gaming habits")
        st.write("• Try taking regular breaks from gaming")
        st.write("• Set strict time limits and ask friends or family to help you stick to them")

st.sidebar.success("Application is working!")
st.sidebar.info("This is a direct version of the Game Addiction Risk Predictor.")
