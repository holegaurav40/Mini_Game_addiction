import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
from datetime import datetime, timedelta

def create_analytics_dashboard(user_data=None, sample_data=None):
    """
    Create a detailed analytics dashboard for visualizing gaming habits
    
    Parameters:
    -----------
    user_data : pandas DataFrame
        User's personal gaming data
    sample_data : pandas DataFrame
        Sample data for population comparison
    """
    st.header("Gaming Analytics Dashboard")
    
    # If no user data, use sample data only
    if user_data is None:
        if sample_data is None:
            st.warning("No data available for analysis. Please complete an assessment first.")
            return
        
        # Use sample data for population analysis
        data = sample_data
        has_user_data = False
    else:
        # Use both user data and sample data
        data = sample_data
        has_user_data = True
        
    # Dashboard sections
    tab1, tab2, tab3, tab4 = st.tabs([
        "Time Analysis", 
        "Behavior Patterns", 
        "Risk Factors",
        "Comparative Analysis"
    ])
    
    with tab1:
        st.subheader("Gaming Time Analysis")
        
        # Weekly gaming pattern
        st.markdown("### Weekly Gaming Pattern")
        
        # Create sample weekly data for visualization
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        
        # Either use actual user data or generate realistic sample
        if has_user_data and 'DailyGamingHours' in user_data:
            # In a real app, this would use actual user data across days
            # For demo, we'll create sample based on the user's daily average
            avg_hours = user_data['DailyGamingHours'].values[0]
            weekly_hours = [
                max(0, avg_hours + np.random.normal(0, 1)),  # Monday
                max(0, avg_hours + np.random.normal(0, 1)),  # Tuesday
                max(0, avg_hours + np.random.normal(0, 1)),  # Wednesday
                max(0, avg_hours + np.random.normal(0, 1)),  # Thursday
                max(0, avg_hours + np.random.normal(0, 1.5)),  # Friday
                max(0, avg_hours + np.random.normal(2, 1.5)),  # Saturday
                max(0, avg_hours + np.random.normal(2, 1.5)),  # Sunday
            ]
        else:
            # General population pattern
            weekly_hours = [2.1, 1.9, 2.3, 2.5, 3.8, 5.2, 4.7]  # Example hours
        
        # Create a DataFrame for plotting
        weekly_df = pd.DataFrame({
            'Day': days,
            'Hours': weekly_hours
        })
        
        # Plot time analysis
        fig = px.bar(weekly_df, x='Day', y='Hours', 
                    title="Gaming Hours by Day of Week",
                    labels={'Hours': 'Average Hours'},
                    color='Hours',
                    color_continuous_scale='Reds')
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Daily gaming schedule heatmap
        st.markdown("### Daily Gaming Schedule")
        st.write("When gaming typically occurs during the day (based on activity patterns)")
        
        # Create a heatmap of gaming hours throughout the day
        hours = list(range(24))
        days_short = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        
        # Create a heatmap matrix (7 days x 24 hours)
        if has_user_data and 'LateNightGaming' in user_data:
            # Adjust based on user's late night gaming tendency
            late_night = user_data['LateNightGaming'].values[0]
            activity_base = np.zeros((7, 24))
            
            # Morning hours (8-12)
            activity_base[:, 8:12] = 0.3
            
            # Afternoon hours (12-18)
            activity_base[:, 12:18] = 0.5
            
            # Evening hours (18-22)
            activity_base[:, 18:22] = 0.7
            
            # Late night hours (22-2)
            late_night_intensity = min(1.0, late_night / 7 + 0.3)
            activity_base[:, 22:] = late_night_intensity
            activity_base[:, 0:2] = late_night_intensity * 0.8
            
            # Weekend boost
            activity_base[5:, :] *= 1.3  # Higher intensity on weekends
            
            # Normalize to 0-1 range
            activity_matrix = activity_base / activity_base.max()
            
        else:
            # General population pattern
            activity_matrix = np.zeros((7, 24))
            
            # Morning hours (9-12)
            activity_matrix[:, 9:12] = np.random.uniform(0.1, 0.3, size=(7, 3))
            
            # Afternoon hours (13-18)
            activity_matrix[:, 13:18] = np.random.uniform(0.3, 0.6, size=(7, 5))
            
            # Evening prime time (19-23)
            activity_matrix[:, 19:23] = np.random.uniform(0.7, 1.0, size=(7, 4))
            
            # Late night (23-01)
            activity_matrix[:, 23:] = np.random.uniform(0.4, 0.8, size=(7, 1))
            activity_matrix[:, 0:1] = np.random.uniform(0.3, 0.7, size=(7, 1))
            
            # Weekend boost (Fri/Sat)
            activity_matrix[4:6, 19:] *= 1.2
            
        # Create heatmap
        fig = px.imshow(
            activity_matrix,
            labels=dict(x="Hour of Day", y="Day of Week", color="Gaming Activity"),
            x=hours,
            y=days_short,
            color_continuous_scale='Reds',
            title="Typical Gaming Activity by Hour and Day"
        )
        
        # Add hour markers
        fig.update_layout(
            xaxis=dict(
                tickmode='array',
                tickvals=list(range(0, 24, 3)),
                ticktext=[f"{h}:00" for h in range(0, 24, 3)]
            )
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Monthly trend analysis (simulated)
        st.markdown("### Monthly Trend Analysis")
        st.write("Gaming hours trend over the past 30 days")
        
        # Generate a date range for the past 30 days
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=29)
        date_range = [start_date + timedelta(days=i) for i in range(30)]
        
        # Generate realistic daily hours with an overall trend and weekend spikes
        if has_user_data and 'DailyGamingHours' in user_data:
            base_hours = user_data['DailyGamingHours'].values[0]
            # Add a slight upward or downward trend
            trend_direction = np.random.choice([-1, 1])  # Random trend direction
            trend_factor = trend_direction * 0.03  # Subtle trend
            
            daily_hours = []
            for i, date in enumerate(date_range):
                # Base value with trend
                base_value = base_hours * (1 + trend_factor * i)
                
                # Weekend boost (Saturday/Sunday)
                if date.weekday() >= 5:  # 5=Saturday, 6=Sunday
                    base_value *= 1.4
                
                # Add random variation
                hours = max(0, base_value + np.random.normal(0, 0.7))
                daily_hours.append(hours)
        else:
            # Sample data
            base_hours = 2.5
            daily_hours = []
            for i, date in enumerate(date_range):
                # Base value
                base_value = base_hours + i * 0.02  # Slight upward trend
                
                # Weekend boost
                if date.weekday() >= 5:
                    base_value *= 1.5
                
                # Add random variation
                hours = max(0, base_value + np.random.normal(0, 0.8))
                daily_hours.append(hours)
        
        # Create DataFrame for plotting
        monthly_df = pd.DataFrame({
            'Date': date_range,
            'Hours': daily_hours,
            'Day': [d.strftime('%a') for d in date_range]
        })
        
        # Create line chart with day of week color coding
        fig = px.line(monthly_df, x='Date', y='Hours', 
                    title="Daily Gaming Hours (Past 30 Days)",
                    markers=True,
                    color='Day',
                    color_discrete_sequence=px.colors.qualitative.Bold)
        
        # Add moving average to show trend
        ma_window = 7
        monthly_df['MA7'] = monthly_df['Hours'].rolling(window=ma_window).mean()
        
        fig.add_trace(
            go.Scatter(
                x=monthly_df['Date'][ma_window-1:],
                y=monthly_df['MA7'][ma_window-1:],
                mode='lines',
                line=dict(width=3, color='black', dash='dash'),
                name=f'{ma_window}-Day Average'
            )
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
    with tab2:
        st.subheader("Gaming Behavior Patterns")
        
        # Game type distribution
        st.markdown("### Game Type Distribution")
        
        # Generate game type data
        if has_user_data and 'GamingTypes' in user_data:
            # Parse user's game types
            user_types = user_data['GamingTypes'].values[0].split(", ") if user_data['GamingTypes'].values[0] != "None" else []
            
            if user_types:
                # Create data based on user's preferences
                game_categories = ["FPS", "MOBA", "RPG", "MMO", "Strategy", "Sports", "Casual", "Puzzle"]
                game_hours = [0] * len(game_categories)
                
                # Assign hours to selected game types
                total_hours = user_data['WeeklyGamingHours'].values[0] if 'WeeklyGamingHours' in user_data else 14
                hours_per_type = total_hours / len(user_types)
                
                for game_type in user_types:
                    if game_type in game_categories:
                        idx = game_categories.index(game_type)
                        game_hours[idx] = hours_per_type
            else:
                # Default distribution if no types selected
                game_categories = ["FPS", "MOBA", "RPG", "MMO", "Strategy", "Sports", "Casual", "Puzzle"]
                game_hours = [2, 1, 3, 2, 1, 2, 2, 1]
        else:
            # Default distribution
            game_categories = ["FPS", "MOBA", "RPG", "MMO", "Strategy", "Sports", "Casual", "Puzzle"]
            game_hours = [5, 3, 8, 7, 4, 2, 3, 4]
        
        # Create DataFrame
        game_df = pd.DataFrame({
            'Category': game_categories,
            'Hours': game_hours
        })
        
        # Create pie chart
        fig = px.pie(game_df, values='Hours', names='Category', 
                    title="Gaming Time by Game Type",
                    color_discrete_sequence=px.colors.qualitative.Bold)
        
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
        
        # Gaming vs. other activities
        st.markdown("### Time Allocation Analysis")
        st.write("How gaming time compares to other daily activities")
        
        # Generate activity distribution data
        if has_user_data:
            gaming_hours = user_data['DailyGamingHours'].values[0] if 'DailyGamingHours' in user_data else 2
            sleep_hours = user_data['SleepHours'].values[0] if 'SleepHours' in user_data else 7
            physical_hours = user_data['PhysicalActivity'].values[0] / 7 if 'PhysicalActivity' in user_data else 0.5  # Convert weekly to daily
            
            # Calculate remaining hours
            work_study_hours = 8  # Assumption
            other_hours = 24 - gaming_hours - sleep_hours - physical_hours - work_study_hours
            
            # Ensure all values are positive
            other_hours = max(0, other_hours)
        else:
            # Default values
            gaming_hours = 3
            sleep_hours = 7
            physical_hours = 0.5
            work_study_hours = 8
            other_hours = 5.5
        
        # Create DataFrame
        activities = ['Gaming', 'Sleep', 'Physical Activity', 'Work/Study', 'Other Activities']
        hours = [gaming_hours, sleep_hours, physical_hours, work_study_hours, other_hours]
        
        activities_df = pd.DataFrame({
            'Activity': activities,
            'Hours': hours
        })
        
        # Create stacked bar chart
        fig = px.bar(activities_df, x='Activity', y='Hours',
                    title="Daily Time Allocation (Hours)",
                    color='Activity',
                    color_discrete_sequence=px.colors.qualitative.Safe)
        
        # Add a horizontal line for 24 hours
        fig.add_shape(
            type='line',
            x0=-0.5,
            x1=4.5,
            y0=24,
            y1=24,
            line=dict(
                color='red',
                width=2,
                dash='dash'
            )
        )
        
        fig.add_annotation(
            x=4,
            y=24,
            text="24 Hour Total",
            showarrow=False,
            font=dict(
                color="red",
                size=12
            )
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Gaming triggers analysis
        st.markdown("### Gaming Trigger Analysis")
        st.write("Common triggers that lead to gaming sessions")
        
        # Define trigger categories and generate realistic data
        triggers = [
            "Boredom", 
            "Stress Relief", 
            "Social Connection", 
            "Achievement/Rewards", 
            "Escape", 
            "Habit/Routine"
        ]
        
        # Generate realistic trigger scores based on user data if available
        if has_user_data:
            # Higher impact scores suggest more stress/escape-based triggers
            social_impact = user_data['SocialLifeImpact'].values[0] if 'SocialLifeImpact' in user_data else 3
            mood_impact = user_data['MoodSwings'].values[0] if 'MoodSwings' in user_data else 3
            
            # Calculate scores with some randomization
            trigger_scores = [
                60 + np.random.normal(0, 10),  # Boredom - common for most
                50 + mood_impact * 5 + np.random.normal(0, 8),  # Stress Relief
                70 - social_impact * 4 + np.random.normal(0, 10),  # Social Connection
                65 + np.random.normal(0, 10),  # Achievement
                40 + mood_impact * 5 + np.random.normal(0, 8),  # Escape
                55 + np.random.normal(0, 10)   # Habit
            ]
        else:
            # Default distribution
            trigger_scores = [68, 72, 45, 60, 50, 65]
        
        # Ensure scores are between 0-100
        trigger_scores = [max(0, min(100, score)) for score in trigger_scores]
        
        # Create DataFrame
        trigger_df = pd.DataFrame({
            'Trigger': triggers,
            'Score': trigger_scores
        })
        
        # Create radar chart
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=trigger_scores,
            theta=triggers,
            fill='toself',
            line=dict(color='rgb(31, 119, 180)'),
            fillcolor='rgba(31, 119, 180, 0.5)',
            name='Trigger Impact'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            ),
            title="Gaming Trigger Analysis",
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
    with tab3:
        st.subheader("Risk Factor Analysis")
        
        # Risk breakdown
        st.markdown("### Risk Factor Breakdown")
        
        # Generate risk factor data based on user input or sample data
        if has_user_data:
            # Calculate risk factors based on user data
            time_factor = (user_data['DailyGamingHours'].values[0] / 16) * 10 if 'DailyGamingHours' in user_data else 3
            social_factor = user_data['SocialLifeImpact'].values[0] / 10 * 10 if 'SocialLifeImpact' in user_data else 2
            neglect_factor = user_data['NeglectResponsibilities'].values[0] / 10 * 10 if 'NeglectResponsibilities' in user_data else 2
            sleep_factor = (1 - user_data['SleepHours'].values[0] / 12) * 10 if 'SleepHours' in user_data else 4
            mood_factor = user_data['MoodSwings'].values[0] / 10 * 10 if 'MoodSwings' in user_data else 3
            
            # Add random variation
            time_factor = max(0, min(10, time_factor + np.random.normal(0, 0.5)))
            social_factor = max(0, min(10, social_factor + np.random.normal(0, 0.5)))
            neglect_factor = max(0, min(10, neglect_factor + np.random.normal(0, 0.5)))
            sleep_factor = max(0, min(10, sleep_factor + np.random.normal(0, 0.5)))
            mood_factor = max(0, min(10, mood_factor + np.random.normal(0, 0.5)))
        else:
            # Sample data
            time_factor = 4.2
            social_factor = 3.5
            neglect_factor = 2.8
            sleep_factor = 5.3
            mood_factor = 3.7
        
        # Create DataFrame
        risk_factors = [
            "Gaming Time", 
            "Social Impact", 
            "Responsibility Neglect", 
            "Sleep Impact", 
            "Mood Dependency"
        ]
        risk_scores = [time_factor, social_factor, neglect_factor, sleep_factor, mood_factor]
        
        risk_df = pd.DataFrame({
            'Factor': risk_factors,
            'Score': risk_scores
        })
        
        # Sort by score for better visualization
        risk_df = risk_df.sort_values(by='Score', ascending=False)
        
        # Create horizontal bar chart
        fig = px.bar(risk_df, y='Factor', x='Score',
                    title="Risk Factor Intensity (0-10 scale)",
                    orientation='h',
                    color='Score',
                    color_continuous_scale='Reds',
                    range_x=[0, 10])
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Risk threshold meter
        st.markdown("### Risk Severity Analysis")
        
        # Calculate overall risk score
        if has_user_data:
            # Get various factors from user data
            hours = user_data['DailyGamingHours'].values[0] if 'DailyGamingHours' in user_data else 2
            social = user_data['SocialLifeImpact'].values[0] if 'SocialLifeImpact' in user_data else 2
            neglect = user_data['NeglectResponsibilities'].values[0] if 'NeglectResponsibilities' in user_data else 2
            mood = user_data['MoodSwings'].values[0] if 'MoodSwings' in user_data else 3
            late_night = user_data['LateNightGaming'].values[0] if 'LateNightGaming' in user_data else 1
            
            # Calculate weighted risk score
            overall_risk = (
                hours * 6 + 
                social * 7 + 
                neglect * 8 + 
                mood * 5 + 
                late_night * 4
            ) / 30  # Scale to 0-10
        else:
            # Sample overall risk
            overall_risk = 4.2
        
        # Scale to percentage
        risk_percentage = overall_risk * 10
        
        # Create gauge chart for overall risk
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_percentage,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Overall Risk Level"},
            gauge={
                'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                'bar': {'color': "darkblue"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, 30], 'color': 'green'},
                    {'range': [30, 60], 'color': 'yellow'},
                    {'range': [60, 85], 'color': 'orange'},
                    {'range': [85, 100], 'color': 'red'},
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': risk_percentage
                }
            }
        ))
        
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # Risk factor correlations
        st.markdown("### Risk Factor Correlations")
        st.write("How different risk factors may be related")
        
        # Create correlation heatmap
        if sample_data is not None and len(sample_data) > 0:
            # Get only numeric columns for correlation
            numeric_cols = sample_data.select_dtypes(include=[np.number]).columns.tolist()
            
            # Filter to relevant columns
            risk_cols = [col for col in numeric_cols if col not in ['Age', 'Id']]
            
            if risk_cols:
                # Calculate correlation matrix
                corr_matrix = sample_data[risk_cols].corr()
                
                # Plot heatmap
                fig, ax = plt.subplots(figsize=(10, 8))
                sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, ax=ax)
                plt.title("Correlation Between Risk Factors")
                st.pyplot(fig)
            else:
                st.write("Insufficient numeric data for correlation analysis")
        else:
            st.write("Insufficient sample data for correlation analysis")
            
    with tab4:
        st.subheader("Comparative Analysis")
        
        # Population comparison
        st.markdown("### Your Gaming Habits vs. Average")
        
        if not has_user_data:
            st.write("Complete an assessment to see how your habits compare to population averages.")
        else:
            # Comparative metrics
            metrics = [
                "Daily Gaming Hours", 
                "Late Night Gaming", 
                "Social Impact", 
                "Physical Activity",
                "Sleep Hours"
            ]
            
            # Get user values
            user_values = [
                user_data['DailyGamingHours'].values[0] if 'DailyGamingHours' in user_data else 0,
                user_data['LateNightGaming'].values[0] if 'LateNightGaming' in user_data else 0,
                user_data['SocialLifeImpact'].values[0] if 'SocialLifeImpact' in user_data else 0,
                user_data['PhysicalActivity'].values[0] if 'PhysicalActivity' in user_data else 0,
                user_data['SleepHours'].values[0] if 'SleepHours' in user_data else 0
            ]
            
            # Average values (realistic defaults)
            avg_values = [2.7, 1.8, 3.2, 4.5, 7.2]
            
            # Calculate percentile ranks (simulated)
            # Higher percentile = more concerning (except for positive metrics like sleep and physical activity)
            user_percentiles = []
            for i, (metric, value) in enumerate(zip(metrics, user_values)):
                if metric in ["Physical Activity", "Sleep Hours"]:
                    # For these metrics, higher values are better
                    percentile = 100 - max(0, min(100, (value / avg_values[i]) * 50))
                else:
                    # For these metrics, lower values are better
                    percentile = max(0, min(100, (value / avg_values[i]) * 100))
                user_percentiles.append(percentile)
            
            # Create DataFrame
            comparison_df = pd.DataFrame({
                'Metric': metrics,
                'Your Value': user_values,
                'Average': avg_values,
                'Percentile': user_percentiles
            })
            
            # Display as table
            st.dataframe(comparison_df)
            
            # Create radar chart comparing user to average
            fig = go.Figure()
            
            # Normalize values for comparison
            norm_user = []
            norm_avg = []
            
            for i, metric in enumerate(metrics):
                if metric in ["Physical Activity", "Sleep Hours"]:
                    # For these metrics, higher values are better, so we invert for visualization
                    max_val = max(user_values[i], avg_values[i]) * 1.2
                    norm_user.append(max_val - user_values[i])
                    norm_avg.append(max_val - avg_values[i])
                else:
                    norm_user.append(user_values[i])
                    norm_avg.append(avg_values[i])
            
            fig.add_trace(go.Scatterpolar(
                r=norm_user,
                theta=metrics,
                fill='toself',
                name='Your Values',
                line=dict(color='blue'),
                fillcolor='rgba(0, 0, 255, 0.2)'
            ))
            
            fig.add_trace(go.Scatterpolar(
                r=norm_avg,
                theta=metrics,
                fill='toself',
                name='Population Average',
                line=dict(color='red'),
                fillcolor='rgba(255, 0, 0, 0.2)'
            ))
            
            fig.update_layout(
                polar=dict(
                    radialaxis=dict(
                        visible=True,
                        showticklabels=False
                    )
                ),
                title="Your Gaming Profile vs. Average",
                showlegend=True
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Display interpretation
            st.markdown("### Interpretation")
            
            # Calculate overall comparison
            better_count = sum(1 for i, metric in enumerate(metrics) if 
                            (metric in ["Physical Activity", "Sleep Hours"] and user_values[i] > avg_values[i]) or
                            (metric not in ["Physical Activity", "Sleep Hours"] and user_values[i] < avg_values[i]))
            
            worse_count = len(metrics) - better_count
            
            if better_count >= worse_count:
                st.success(f"Your gaming habits are healthier than average in {better_count} out of {len(metrics)} metrics.")
            else:
                st.warning(f"Your gaming habits are less healthy than average in {worse_count} out of {len(metrics)} metrics.")
            
            # Specific insights
            st.subheader("Key Insights")
            
            # Generate insights based on comparisons
            insights = []
            
            # Gaming time insight
            if 'DailyGamingHours' in user_data:
                if user_data['DailyGamingHours'].values[0] > avg_values[0] * 1.5:
                    insights.append("You spend significantly more time gaming than average. Consider setting time limits.")
                elif user_data['DailyGamingHours'].values[0] < avg_values[0]:
                    insights.append("Your gaming time is below average, indicating good time management.")
            
            # Late night gaming insight
            if 'LateNightGaming' in user_data:
                if user_data['LateNightGaming'].values[0] > avg_values[1] * 1.3:
                    insights.append("Your late-night gaming frequency is higher than average, which may impact sleep quality.")
            
            # Social impact insight
            if 'SocialLifeImpact' in user_data:
                if user_data['SocialLifeImpact'].values[0] > avg_values[2]:
                    insights.append("Gaming appears to have a greater impact on your social life than for the average gamer.")
            
            # Physical activity insight
            if 'PhysicalActivity' in user_data:
                if user_data['PhysicalActivity'].values[0] < avg_values[3] * 0.7:
                    insights.append("Your physical activity level is lower than recommended, which may be related to gaming habits.")
                elif user_data['PhysicalActivity'].values[0] > avg_values[3]:
                    insights.append("You maintain good physical activity levels despite gaming, which is excellent for health.")
            
            # Sleep insight
            if 'SleepHours' in user_data:
                if user_data['SleepHours'].values[0] < 7:
                    insights.append("Your sleep duration is below the recommended 7-9 hours, which may affect overall wellbeing.")
            
            # Display insights
            for insight in insights:
                st.write(f"• {insight}")
            
            if not insights:
                st.write("Complete more assessments to receive personalized insights.")
    
    return

def get_time_series_projection(user_data, projection_days=30):
    """
    Generate a time series projection of addiction risk based on current trends
    
    Parameters:
    -----------
    user_data : pandas DataFrame
        User's gaming behavior data
    projection_days : int
        Number of days to project into the future
        
    Returns:
    --------
    projection_df : pandas DataFrame
        DataFrame with dates and projected risk scores
    """
    # Current risk factors from user data
    if user_data is None:
        return None
    
    # Extract key metrics
    current_hours = user_data['DailyGamingHours'].values[0] if 'DailyGamingHours' in user_data else 3
    current_social = user_data['SocialLifeImpact'].values[0] if 'SocialLifeImpact' in user_data else 3
    current_neglect = user_data['NeglectResponsibilities'].values[0] if 'NeglectResponsibilities' in user_data else 2
    
    # Calculate initial risk score (0-100)
    initial_risk = min(100, max(0, (current_hours * 5 + current_social * 3 + current_neglect * 4) * 2))
    
    # Project trend based on current patterns
    # If metrics are already high, risk increases faster
    trend_factor = 0.2 if initial_risk > 60 else 0.1 if initial_risk > 30 else -0.05
    
    # Generate dates for projection
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=15)  # Include some history
    projection_end = end_date + timedelta(days=projection_days)
    
    date_range = []
    current_date = start_date
    while current_date <= projection_end:
        date_range.append(current_date)
        current_date += timedelta(days=1)
    
    # Calculate risk scores with realistic variations
    risk_scores = []
    baseline = initial_risk
    
    # Historical data (slightly randomized around the initial risk)
    for i in range(16):  # 15 days of history + today
        historical_risk = baseline + np.random.normal(0, 3)
        historical_risk = min(100, max(0, historical_risk))
        risk_scores.append(historical_risk)
    
    # Projection
    for i in range(1, projection_days + 1):
        projected_risk = baseline + (trend_factor * i) + np.random.normal(0, 2)
        projected_risk = min(100, max(0, projected_risk))
        risk_scores.append(projected_risk)
    
    # Create DataFrame
    projection_df = pd.DataFrame({
        'Date': date_range,
        'Risk': risk_scores,
        'Type': ['Historical'] * 16 + ['Projected'] * projection_days
    })
    
    return projection_df