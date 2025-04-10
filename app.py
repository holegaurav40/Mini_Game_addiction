import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
from sklearn.model_selection import train_test_split

from model import train_model, predict_risk
from data_preprocessing import preprocess_data
from visualization import plot_risk_gauge, plot_feature_importance, plot_risk_distribution
from educational_resources import display_educational_resources, get_recommendations
from utils import save_data, load_data, create_example_dataset
from analytics_dashboard import create_analytics_dashboard, get_time_series_projection

# Set page configuration
st.set_page_config(
    page_title="Game Addiction Risk Predictor",
    page_icon="🎮",
    layout="wide"
)

# Debug message
st.sidebar.success("Application is running successfully!")

# Initialize session state variables if they don't exist
if 'model' not in st.session_state:
    st.session_state.model = None
if 'training_data' not in st.session_state:
    st.session_state.training_data = None
if 'preprocessor' not in st.session_state:
    st.session_state.preprocessor = None
if 'feature_importance' not in st.session_state:
    st.session_state.feature_importance = None
if 'user_data' not in st.session_state:
    st.session_state.user_data = None
if 'assessment_history' not in st.session_state:
    st.session_state.assessment_history = []

# Main page header
st.title("Game Addiction Risk Predictor")
st.markdown("""
This application helps identify potential gaming addiction risks based on behavioral patterns.
Complete the questionnaire below or upload existing data to get an assessment.
""")

# Create main tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Predict Your Risk", "Analytics Dashboard", "Train Model", "About Gaming Addiction", "Resources"])

with tab1:
    st.header("Gaming Behavior Assessment")
    st.markdown("Please fill out the following information about your gaming habits:")
    
    # User data collection form
    with st.form("prediction_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            age = st.number_input("Age", min_value=10, max_value=80, value=25)
            gender = st.selectbox("Gender", options=["Male", "Female", "Other"])
            daily_hours = st.slider("Average Daily Gaming Hours", 0.0, 24.0, 2.0, 0.5)
            weekly_hours = st.slider("Weekly Gaming Hours", 0.0, 168.0, 14.0, 1.0)
            late_night = st.slider("Late Night Gaming Sessions per Week", 0, 7, 1)
            
        with col2:
            neglect_responsibilities = st.slider("How often do you neglect responsibilities to play games? (0-10)", 0, 10, 2)
            social_life_impact = st.slider("Impact on Social Life (0-10)", 0, 10, 2)
            physical_activity = st.slider("Weekly Physical Activity Hours", 0.0, 40.0, 3.0, 0.5)
            sleep_hours = st.slider("Average Sleep Hours per Night", 0.0, 12.0, 7.0, 0.5)
            mood_swings = st.slider("Gaming-related Mood Swings (0-10)", 0, 10, 3)
        
        gaming_type = st.multiselect("Types of Games Played", 
                                    options=["FPS", "MOBA", "RPG", "MMO", "Strategy", "Sports", "Casual", "Puzzle"])
        
        in_game_purchases = st.slider("Monthly In-Game Purchases ($)", 0, 1000, 20)
        
        # Form submission button
        submitted = st.form_submit_button("Predict Risk")
    
    # Handle prediction when form is submitted
    if submitted:
        # Check if model exists
        if st.session_state.model is None:
            st.warning("No trained model found. Please go to the 'Train Model' tab to create a model first or use the default model.")
            if st.button("Use Default Model"):
                # Create example dataset and train default model
                example_data = create_example_dataset()
                X, y, preprocessor = preprocess_data(example_data)
                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
                model, feature_importance = train_model(X_train, y_train)
                
                # Save model and preprocessor to session state
                st.session_state.model = model
                st.session_state.preprocessor = preprocessor
                st.session_state.feature_importance = feature_importance
                st.session_state.training_data = example_data
                
                st.success("Default model trained successfully!")
                st.rerun()
        else:
            # Prepare user data for prediction
            gaming_type_str = ", ".join(gaming_type) if gaming_type else "None"
            user_data = pd.DataFrame({
                'Age': [age],
                'Gender': [gender],
                'DailyGamingHours': [daily_hours],
                'WeeklyGamingHours': [weekly_hours], 
                'LateNightGaming': [late_night],
                'NeglectResponsibilities': [neglect_responsibilities],
                'SocialLifeImpact': [social_life_impact],
                'PhysicalActivity': [physical_activity],
                'SleepHours': [sleep_hours],
                'MoodSwings': [mood_swings],
                'GamingTypes': [gaming_type_str],
                'InGamePurchases': [in_game_purchases]
            })
            
            # Make prediction
            risk_score, risk_category, contributing_factors = predict_risk(
                user_data, st.session_state.model, st.session_state.preprocessor, st.session_state.feature_importance
            )
            
            # Save user data for the analytics dashboard
            st.session_state.user_data = user_data
            
            # Display results
            st.subheader("Your Gaming Addiction Risk Assessment")
            
            col1, col2 = st.columns([2, 3])
            
            with col1:
                plot_risk_gauge(risk_score)
                st.markdown(f"**Risk Category: {risk_category}**")
                
            with col2:
                st.subheader("Key Contributing Factors")
                for factor, importance in contributing_factors.items():
                    st.write(f"- **{factor}**: {importance:.1f}%")
            
            # Recommendations
            st.subheader("Recommendations")
            recommendations = get_recommendations(risk_category, contributing_factors)
            for rec in recommendations:
                st.write(f"- {rec}")

with tab2:
    st.header("Analytics Dashboard")
    
    # Check if user has completed an assessment
    if st.session_state.user_data is None:
        st.info("Complete an assessment in the 'Predict Your Risk' tab to view detailed analytics.")
        
        if st.button("Use Sample Data for Demo"):
            # Create sample user data for demonstration purposes
            sample_user_data = pd.DataFrame({
                'Age': [25],
                'Gender': ['Male'],
                'DailyGamingHours': [3.5],
                'WeeklyGamingHours': [24.5], 
                'LateNightGaming': [3],
                'NeglectResponsibilities': [4],
                'SocialLifeImpact': [5],
                'PhysicalActivity': [2.0],
                'SleepHours': [6.5],
                'MoodSwings': [6],
                'GamingTypes': ["FPS, RPG, MMO"],
                'InGamePurchases': [75]
            })
            
            st.session_state.user_data = sample_user_data
            
            # Generate sample data for population comparison
            example_data = create_example_dataset(n_samples=200)
            st.session_state.training_data = example_data
            
            st.success("Sample data loaded for demonstration purposes.")
            st.rerun()
    else:
        # Create analytics dashboard with user data and population data
        create_analytics_dashboard(user_data=st.session_state.user_data, sample_data=st.session_state.training_data)
        
        # Add future risk projection if available
        projection_data = get_time_series_projection(st.session_state.user_data)
        
        if projection_data is not None:
            st.subheader("Future Risk Projection")
            st.write("How your risk level may change in the coming month (based on current habits)")
            
            # Split data into historical and future
            historical = projection_data[projection_data['Type'] == 'Historical']
            future = projection_data[projection_data['Type'] == 'Projected']
            
            # Create projection chart
            fig = px.line(projection_data, x='Date', y='Risk', 
                        color='Type',
                        title="Gaming Addiction Risk Projection",
                        labels={'Risk': 'Risk Score (0-100)'},
                        color_discrete_map={'Historical': 'blue', 'Projected': 'red'})
            
            # Add today marker
            today_idx = 15  # The 16th index in our data represents today
            today_data = projection_data.iloc[today_idx]
            
            fig.add_vline(x=today_data['Date'], line_dash="dash", line_color="green")
            fig.add_annotation(
                x=today_data['Date'],
                y=max(projection_data['Risk']) * 0.9,
                text="Today",
                showarrow=False,
                font=dict(color="green", size=12)
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Risk intervention modeling
            st.subheader("Intervention Modeling")
            
            intervention_options = st.selectbox(
                "Select an intervention to model its impact:",
                [
                    "Reduce daily gaming by 1 hour",
                    "Limit late night gaming sessions",
                    "Increase physical activity",
                    "Improve sleep schedule",
                    "No intervention"
                ]
            )
            
            if intervention_options != "No intervention":
                # Create a modified projection with intervention
                intervention_data = projection_data.copy()
                
                # Apply intervention effect (reduce risk progressively)
                future_indices = intervention_data['Type'] == 'Projected'
                
                # Different effects for different interventions
                if intervention_options == "Reduce daily gaming by 1 hour":
                    effect_strength = 0.6
                elif intervention_options == "Limit late night gaming sessions":
                    effect_strength = 0.4
                elif intervention_options == "Increase physical activity":
                    effect_strength = 0.5
                elif intervention_options == "Improve sleep schedule":
                    effect_strength = 0.45
                else:
                    effect_strength = 0
                
                # Apply effect (stronger effect over time)
                days = range(len(intervention_data[future_indices]))
                effect = [min(effect_strength * 3, effect_strength * (d/5)) for d in days]
                intervention_data.loc[future_indices, 'Risk'] = intervention_data.loc[future_indices, 'Risk'] - effect
                
                # Create comparison chart
                fig = px.line(projection_data, x='Date', y='Risk',
                            title="Impact of Intervention on Risk Projection",
                            labels={'Risk': 'Risk Score (0-100)'},
                            color_discrete_sequence=['gray'])
                
                fig.add_scatter(
                    x=intervention_data['Date'][future_indices],
                    y=intervention_data['Risk'][future_indices],
                    mode='lines+markers',
                    name='With Intervention',
                    line=dict(color='green', width=3)
                )
                
                # Add today marker
                fig.add_vline(x=today_data['Date'], line_dash="dash", line_color="green")
                fig.add_annotation(
                    x=today_data['Date'],
                    y=max(projection_data['Risk']) * 0.9,
                    text="Today",
                    showarrow=False,
                    font=dict(color="green", size=12)
                )
                
                fig.add_annotation(
                    x=intervention_data['Date'].iloc[-1],
                    y=intervention_data['Risk'].iloc[-1],
                    text=f"Projected reduction: {effect_strength * 3:.1f} points",
                    showarrow=True,
                    font=dict(color="green")
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Display recommendation based on intervention
                st.subheader("Intervention Strategy")
                
                if intervention_options == "Reduce daily gaming by 1 hour":
                    st.markdown("""
                    ### Daily Gaming Reduction Plan
                    
                    1. **Set Clear Time Limits**
                       - Use gaming platform time controls
                       - Set alarms to signal when gaming time is up
                       
                    2. **Gradual Reduction**
                       - Reduce gaming time by 15 minutes per day
                       - Reach your goal over a 2-week period
                       
                    3. **Alternative Activities**
                       - Plan specific activities to replace gaming time
                       - Consider physical activities, reading, or social interactions
                    """)
                
                elif intervention_options == "Limit late night gaming sessions":
                    st.markdown("""
                    ### Late Night Gaming Reduction Plan
                    
                    1. **Establish a Gaming Curfew**
                       - Set a firm cut-off time (e.g., 9 PM or 10 PM)
                       - Use apps or router settings to enforce if needed
                       
                    2. **Create a Pre-Sleep Routine**
                       - Develop a 30-minute wind-down routine
                       - Avoid screens and bright lights before bed
                       
                    3. **Morning Alternative**
                       - Consider shifting some gaming time to morning hours
                       - Set a reasonable wake-up time to maintain sleep schedule
                    """)
                
                elif intervention_options == "Increase physical activity":
                    st.markdown("""
                    ### Physical Activity Increase Plan
                    
                    1. **Start Small**
                       - Begin with 10-15 minute exercise sessions
                       - Gradually increase to 30+ minutes per day
                       
                    2. **Find Activities You Enjoy**
                       - Consider activities similar to games you enjoy
                       - Try sports, hiking, running, or cycling
                       
                    3. **Exercise Game Integration**
                       - Consider VR fitness games or exergaming
                       - Use fitness apps with gamification elements
                    """)
                
                elif intervention_options == "Improve sleep schedule":
                    st.markdown("""
                    ### Sleep Improvement Plan
                    
                    1. **Consistent Sleep Schedule**
                       - Go to bed and wake up at the same time daily
                       - Aim for 7-9 hours of sleep per night
                       
                    2. **Pre-Sleep Routine**
                       - Avoid screens 1 hour before bed
                       - Consider reading, meditation, or light stretching
                       
                    3. **Sleep Environment Optimization**
                       - Keep your bedroom cool, dark, and quiet
                       - Remove gaming devices from the bedroom
                    """)
                
            # Allow saving the assessment and results
            st.subheader("Save Assessment Results")
            
            if st.button("Save Current Assessment"):
                # In a real app, this would save to a database
                assessment_timestamp = pd.Timestamp.now()
                
                # Get relevant metrics
                cur_risk = today_data['Risk']
                
                # Save to session state for now (in a real app, save to DB)
                if 'saved_assessments' not in st.session_state:
                    st.session_state.saved_assessments = []
                
                st.session_state.saved_assessments.append({
                    'date': assessment_timestamp,
                    'risk_score': cur_risk,
                    'user_data': st.session_state.user_data.copy()
                })
                
                st.success(f"Assessment saved! You have {len(st.session_state.saved_assessments)} saved assessments.")

with tab3:
    st.header("Train Addiction Risk Model")
    st.markdown("""
    Train a custom model using your own data or use our example dataset.
    
    **Data Format Requirements:**
    - CSV format with headers
    - Must include behavioral metrics like gaming hours, social impact, etc.
    - Should have a 'RiskLevel' or similar column as target variable
    """)
    
    train_option = st.radio("Training Options:", ["Use Example Dataset", "Upload Your Own Data"])
    
    if train_option == "Use Example Dataset":
        if st.button("Generate Example Dataset and Train Model"):
            with st.spinner("Generating example dataset and training model..."):
                # Create example dataset
                example_data = create_example_dataset()
                st.session_state.training_data = example_data
                
                # Show sample of the data
                st.write("Sample of generated training data:")
                st.dataframe(example_data.head())
                
                # Preprocess data
                X, y, preprocessor = preprocess_data(example_data)
                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
                
                # Train model
                model, feature_importance = train_model(X_train, y_train)
                
                # Save model and preprocessor to session state
                st.session_state.model = model
                st.session_state.preprocessor = preprocessor
                st.session_state.feature_importance = feature_importance
                
                # Show feature importance
                st.subheader("Feature Importance")
                fig = plot_feature_importance(feature_importance)
                st.pyplot(fig)
                
                st.success("Model trained successfully!")
                
    else:  # Upload option
        uploaded_file = st.file_uploader("Upload CSV file with training data", type=["csv"])
        
        if uploaded_file is not None:
            try:
                data = pd.read_csv(uploaded_file)
                st.write("Preview of uploaded data:")
                st.dataframe(data.head())
                
                # Allow user to select target column
                target_col = st.selectbox("Select target column (risk level)", options=data.columns.tolist())
                
                if st.button("Train Model"):
                    with st.spinner("Training model..."):
                        st.session_state.training_data = data
                        
                        # Preprocess data
                        X, y, preprocessor = preprocess_data(data, target_column=target_col)
                        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
                        
                        # Train model
                        model, feature_importance = train_model(X_train, y_train)
                        
                        # Save model and preprocessor to session state
                        st.session_state.model = model
                        st.session_state.preprocessor = preprocessor
                        st.session_state.feature_importance = feature_importance
                        
                        # Show feature importance
                        st.subheader("Feature Importance")
                        fig = plot_feature_importance(feature_importance)
                        st.pyplot(fig)
                        
                        st.success("Model trained successfully!")
            
            except Exception as e:
                st.error(f"Error processing uploaded file: {e}")
    
    # Display training data statistics if available
    if st.session_state.training_data is not None:
        with st.expander("Training Data Statistics"):
            st.write("Distribution of Risk Levels in Training Data")
            fig = plot_risk_distribution(st.session_state.training_data)
            st.pyplot(fig)
            
            st.write("Data Summary")
            st.dataframe(st.session_state.training_data.describe())

with tab4:
    st.header("Understanding Gaming Addiction")
    
    st.subheader("What is Gaming Addiction?")
    st.markdown("""
    Gaming addiction, also known as gaming disorder, is recognized by the World Health Organization as a pattern of 
    persistent or recurrent gaming behavior that takes precedence over other life interests and daily activities.
    
    The condition is characterized by:
    - Impaired control over gaming (frequency, intensity, duration)
    - Increasing priority given to gaming over other activities
    - Continuation or escalation of gaming despite negative consequences
    """)
    
    st.subheader("Warning Signs")
    st.markdown("""
    - Preoccupation with gaming
    - Withdrawal symptoms when not playing (irritability, anxiety)
    - Tolerance (needing to play more to achieve satisfaction)
    - Unsuccessful attempts to control gaming habits
    - Loss of interest in previous hobbies and activities
    - Continuing to game despite problems it causes
    - Deceiving family members or others about gaming time
    - Using gaming to escape negative moods
    - Risking or losing relationships or opportunities due to gaming
    """)
    
    st.subheader("Risk Factors")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Individual Factors:**
        - Age (adolescents and young adults at higher risk)
        - Pre-existing mental health conditions
        - Poor impulse control
        - Sensation-seeking personality
        - Low self-esteem
        """)
    
    with col2:
        st.markdown("""
        **Environmental Factors:**
        - Social isolation
        - Easy access to games
        - Lack of parental oversight
        - High stress environments
        - Peer influence
        """)

with tab5:
    display_educational_resources()
