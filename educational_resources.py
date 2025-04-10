import streamlit as st

def display_educational_resources():
    """
    Display educational resources about gaming addiction and healthy gaming habits.
    """
    st.header("Gaming Addiction Resources")
    
    st.subheader("Educational Content")
    
    resources = [
        {
            "title": "Understanding Gaming Disorder",
            "source": "World Health Organization",
            "description": "Official information about gaming disorder, its classification, and impacts.",
            "link": "https://www.who.int/news-room/q-a-detail/gaming-disorder"
        },
        {
            "title": "Internet Gaming",
            "source": "American Psychiatric Association",
            "description": "Overview of internet gaming disorder, symptoms, and treatment options.",
            "link": "https://www.psychiatry.org/patients-families/internet-gaming"
        },
        {
            "title": "Gaming Addiction Treatment",
            "source": "Psychology Today",
            "description": "Resources for finding treatment for gaming addiction.",
            "link": "https://www.psychologytoday.com/us/basics/gaming-disorder"
        },
        {
            "title": "Digital Wellbeing Tools",
            "source": "Various platforms",
            "description": "Most gaming platforms and mobile devices now offer digital wellbeing tools to monitor and limit game time.",
            "link": "https://www.humanetech.com/digital-wellbeing-resources"
        }
    ]
    
    # Display resources
    for resource in resources:
        st.markdown(f"**{resource['title']}** - *{resource['source']}*")
        st.markdown(resource['description'])
        st.markdown(f"[Learn more]({resource['link']})")
        st.markdown("---")
    
    st.subheader("Healthy Gaming Tips")
    
    tips = [
        "**Set time limits**: Establish clear boundaries for gaming sessions.",
        "**Take regular breaks**: Follow the 20-20-20 rule - every 20 minutes, look at something 20 feet away for 20 seconds.",
        "**Maintain physical activity**: Balance screen time with regular exercise.",
        "**Prioritize responsibilities**: Ensure gaming doesn't interfere with work, school, or relationships.",
        "**Monitor physical symptoms**: Pay attention to eyestrain, headaches, or discomfort.",
        "**Create a healthy gaming environment**: Set up proper ergonomics and lighting.",
        "**Practice mindful gaming**: Be conscious of how games make you feel and why you're playing.",
        "**Diversify activities**: Engage in a variety of recreational activities beyond gaming."
    ]
    
    for tip in tips:
        st.markdown(tip)
    
    st.subheader("Support Lines")
    
    support_lines = [
        {
            "name": "National Problem Gambling Helpline",
            "contact": "1-800-522-4700",
            "description": "24/7 confidential helpline for gambling and gaming addictions"
        },
        {
            "name": "SAMHSA's National Helpline",
            "contact": "1-800-662-4357",
            "description": "Treatment referral and information service for individuals facing mental health or substance use disorders"
        }
    ]
    
    for line in support_lines:
        st.markdown(f"**{line['name']}**: {line['contact']}")
        st.markdown(line['description'])
        st.markdown("---")
    
    st.markdown("""
    **Disclaimer**: This application provides general information and is not a substitute for professional medical advice. 
    If you or someone you know is struggling with gaming addiction, please consult with a healthcare professional.
    """)


def get_recommendations(risk_category, contributing_factors):
    """
    Generate recommendations based on risk category and contributing factors.
    
    Parameters:
    -----------
    risk_category : str
        Risk category (Low, Moderate, High, Very High)
    contributing_factors : dict
        Dictionary of top contributing factors and their importance
        
    Returns:
    --------
    recommendations : list
        List of recommendation strings
    """
    recommendations = []
    
    # Basic recommendations based on risk category
    if risk_category == "Low":
        recommendations.extend([
            "Continue your balanced approach to gaming.",
            "Maintain your current healthy gaming habits."
        ])
    
    elif risk_category == "Moderate":
        recommendations.extend([
            "Consider setting specific time limits for gaming sessions.",
            "Track your gaming hours to maintain awareness of your habits.",
            "Ensure gaming doesn't interfere with your sleep schedule."
        ])
    
    elif risk_category == "High":
        recommendations.extend([
            "Establish strict gaming schedules to reduce overall time spent.",
            "Use platform tools to set time limits on your gaming.",
            "Consider speaking with a counselor about healthy gaming habits.",
            "Actively pursue alternative hobbies and activities."
        ])
    
    elif risk_category == "Very High":
        recommendations.extend([
            "Consider seeking professional help from a therapist specializing in behavioral addictions.",
            "Take a short break from gaming to reset habits.",
            "Implement strict controls on gaming platforms.",
            "Ask friends or family to help monitor your gaming habits.",
            "Join support groups for gaming addiction."
        ])
    
    # Specific recommendations based on contributing factors
    for factor in contributing_factors:
        if factor == "DailyGamingHours" or factor == "WeeklyGamingHours":
            recommendations.append("Reduce your gaming hours gradually by scheduling alternative activities.")
        
        elif factor == "LateNightGaming":
            recommendations.append("Avoid gaming at least one hour before bedtime to improve sleep quality.")
        
        elif factor == "NeglectResponsibilities":
            recommendations.append("Create a daily schedule that prioritizes responsibilities before gaming.")
        
        elif factor == "SocialLifeImpact":
            recommendations.append("Dedicate specific days for in-person social activities with friends and family.")
        
        elif factor == "PhysicalActivity":
            recommendations.append("Incorporate physical activity breaks between gaming sessions.")
        
        elif factor == "SleepHours":
            recommendations.append("Establish a consistent sleep schedule and stick to it regardless of gaming interests.")
        
        elif factor == "MoodSwings":
            recommendations.append("Practice mindfulness while gaming and take breaks when you notice emotional reactions.")
        
        elif factor == "InGamePurchases":
            recommendations.append("Set a strict monthly budget for in-game purchases and track your spending.")
    
    # Remove duplicates while preserving order
    seen = set()
    unique_recommendations = []
    for rec in recommendations:
        if rec not in seen:
            seen.add(rec)
            unique_recommendations.append(rec)
    
    return unique_recommendations[:8]  # Limit to top 8 recommendations
