import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set page configuration
st.set_page_config(
    page_title="Game Addiction Risk Predictor",
    page_icon="🎮",
    layout="wide"
)

# Add debug message
st.sidebar.success("Application is running successfully!")

# Main page header
st.title("Game Addiction Risk Predictor - Simple Version")
st.markdown("""
This application helps identify potential gaming addiction risks based on behavioral patterns.
Complete the questionnaire below to get an assessment.
""")

# User data collection form
with st.form("simple_prediction_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age", min_value=10, max_value=80, value=25)
        gender = st.selectbox("Gender", options=["Male", "Female", "Other"])
        daily_hours = st.slider("Average Daily Gaming Hours", 0.0, 24.0, 2.0, 0.5)
        weekly_hours = st.slider("Weekly Gaming Hours", 0.0, 168.0, 14.0, 1.0)
        
    with col2:
        neglect_responsibilities = st.slider("How often do you neglect responsibilities to play games? (0-10)", 0, 10, 2)
        social_life_impact = st.slider("Impact on Social Life (0-10)", 0, 10, 2)
        physical_activity = st.slider("Weekly Physical Activity Hours", 0.0, 40.0, 3.0, 0.5)
        sleep_hours = st.slider("Average Sleep Hours per Night", 0.0, 12.0, 7.0, 0.5)
    
    gaming_type = st.multiselect("Types of Games Played", 
                                options=["FPS", "MOBA", "RPG", "MMO", "Strategy", "Sports", "Casual", "Puzzle"])
    
    # Form submission button
    submitted = st.form_submit_button("Calculate Risk")

# Handle prediction when form is submitted
if submitted:
    # Simple calculation for demo purposes
    risk_score = (
        0.3 * daily_hours / 16 +
        0.2 * (1 - sleep_hours / 12) +
        0.15 * neglect_responsibilities / 10 +
        0.15 * social_life_impact / 10 +
        0.1 * (1 - physical_activity / 20) +
        0.1 * len(gaming_type) / 8
    ) * 100
    
    # Determine risk category
    if risk_score < 25:
        risk_category = "Low"
    elif risk_score < 50:
        risk_category = "Moderate"
    elif risk_score < 75:
        risk_category = "High"
    else:
        risk_category = "Very High"
    
    # Display results
    st.subheader("Your Gaming Addiction Risk Assessment")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Create a gauge chart
        fig, ax = plt.subplots(figsize=(5, 3), subplot_kw={'projection': 'polar'})
        gauge_min, gauge_max = 0, 100
        gauge_range = gauge_max - gauge_min
        theta = (1 - (risk_score - gauge_min) / gauge_range) * np.pi
        ax.set_theta_direction(-1)
        ax.set_theta_offset(np.pi / 2)
        ax.set_rlim(0, 1)
        ax.grid(False)
        ax.set_xticklabels([])
        ax.set_yticklabels([])
        theta_range = np.linspace(0, np.pi, 100)
        r = np.ones_like(theta_range) * 0.9
        ax.plot(theta_range, r, color='lightgray', linewidth=10, alpha=0.5)
        ax.plot([theta, theta], [0, 0.9], color='red', linewidth=15)
        ax.text(np.pi/2, 0.5, f"{risk_score:.1f}%", ha='center', va='center', fontsize=16, fontweight='bold')
        ax.spines['polar'].set_visible(False)
        st.pyplot(fig)
        
        st.markdown(f"**Risk Category: {risk_category}**")
    
    with col2:
        st.subheader("Recommendations")
        
        if risk_category == "Low":
            recommendations = [
                "Continue your balanced approach to gaming.",
                "Maintain your current healthy gaming habits."
            ]
        elif risk_category == "Moderate":
            recommendations = [
                "Consider setting specific time limits for gaming sessions.",
                "Track your gaming hours to maintain awareness of your habits.",
                "Ensure gaming doesn't interfere with your sleep schedule."
            ]
        elif risk_category == "High":
            recommendations = [
                "Establish strict gaming schedules to reduce overall time spent.",
                "Use platform tools to set time limits on your gaming.",
                "Consider speaking with a counselor about healthy gaming habits.",
                "Actively pursue alternative hobbies and activities."
            ]
        else:  # Very High
            recommendations = [
                "Consider seeking professional help for behavioral addiction.",
                "Take a short break from gaming to reset habits.",
                "Implement strict controls on gaming platforms.",
                "Ask friends or family to help monitor your gaming habits."
            ]
        
        for rec in recommendations:
            st.write(f"- {rec}")

# Add educational resources
with st.expander("Educational Resources"):
    st.subheader("What is Gaming Addiction?")
    st.markdown("""
    Gaming addiction, also known as gaming disorder, is recognized by the World Health Organization as a pattern of 
    persistent or recurrent gaming behavior that takes precedence over other life interests and daily activities.
    
    The condition is characterized by:
    - Impaired control over gaming (frequency, intensity, duration)
    - Increasing priority given to gaming over other activities
    - Continuation or escalation of gaming despite negative consequences
    """)
    
    st.subheader("Support Lines")
    st.markdown("""
    **National Problem Gambling Helpline**: 1-800-522-4700
    24/7 confidential helpline for gambling and gaming addictions
    
    **SAMHSA's National Helpline**: 1-800-662-4357
    Treatment referral and information service for individuals facing mental health issues
    """)