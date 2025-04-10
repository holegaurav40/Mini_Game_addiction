import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

def plot_risk_gauge(risk_score):
    """
    Create a gauge chart to visualize the addiction risk score.
    
    Parameters:
    -----------
    risk_score : float
        Risk score (0-100)
        
    Returns:
    --------
    fig : matplotlib figure
        The generated figure is displayed directly in Streamlit
    """
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(5, 3), subplot_kw={'projection': 'polar'})
    
    # Define the gauge parameters
    gauge_min, gauge_max = 0, 100
    gauge_range = gauge_max - gauge_min
    
    # Convert score to radians for the gauge
    theta = (1 - (risk_score - gauge_min) / gauge_range) * np.pi
    
    # Create the color gradient
    cmap = plt.cm.RdYlGn_r
    color = cmap(risk_score / 100)
    
    # Draw the gauge background
    ax.set_theta_direction(-1)
    ax.set_theta_offset(np.pi / 2)
    
    # Set the limits for the plot
    ax.set_rlim(0, 1)
    
    # Remove radial and angular gridlines
    ax.grid(False)
    
    # Remove tick marks
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    
    # Create the gauge background (semi-circle)
    theta_range = np.linspace(0, np.pi, 100)
    r = np.ones_like(theta_range) * 0.9
    ax.plot(theta_range, r, color='lightgray', linewidth=10, alpha=0.5)
    
    # Create the gauge value indicator
    ax.plot([theta, theta], [0, 0.9], color=color, linewidth=15)
    
    # Add risk score text
    ax.text(np.pi/2, 0.5, f"{risk_score:.1f}%", ha='center', va='center', 
            fontsize=16, fontweight='bold')
    
    # Add risk level zones
    risk_levels = ['Low', 'Moderate', 'High', 'Very High']
    positions = [0.125*np.pi, 0.375*np.pi, 0.625*np.pi, 0.875*np.pi]
    
    for level, pos in zip(risk_levels, positions):
        ax.text(pos, 0.7, level, ha='center', va='center', fontsize=8)
    
    # Disable axis lines
    ax.spines['polar'].set_visible(False)
    
    return fig


def plot_feature_importance(feature_importance, top_n=10):
    """
    Create a bar chart of feature importance.
    
    Parameters:
    -----------
    feature_importance : dict
        Dictionary of feature importance values
    top_n : int
        Number of top features to display
        
    Returns:
    --------
    fig : matplotlib figure
        The generated figure
    """
    # Get top N features
    top_features = {k: v for k, v in list(feature_importance.items())[:top_n]}
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Create horizontal bar chart
    features = list(top_features.keys())
    values = list(top_features.values())
    
    # Reverse the order so the most important is at the top
    features.reverse()
    values.reverse()
    
    # Create a gradient colormap
    colors = plt.cm.viridis(np.linspace(0.1, 0.9, len(features)))
    
    bars = ax.barh(features, values, color=colors)
    
    # Add values at the end of each bar
    for i, bar in enumerate(bars):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2, 
                f"{values[i]:.1f}%", va='center')
    
    # Remove top and right spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Add labels and title
    ax.set_xlabel('Importance (%)')
    ax.set_title('Top Features for Gaming Addiction Risk')
    
    # Add grid
    ax.grid(axis='x', linestyle='--', alpha=0.7)
    
    # Adjust layout
    plt.tight_layout()
    
    return fig


def plot_risk_distribution(data):
    """
    Create a pie chart of risk level distribution from the dataset.
    
    Parameters:
    -----------
    data : pandas DataFrame
        Dataset containing risk levels
        
    Returns:
    --------
    fig : matplotlib figure
        The generated figure
    """
    # Count risk levels
    if 'RiskLevel' in data.columns:
        risk_counts = data['RiskLevel'].value_counts()
        
        # Create figure
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Define colors for risk levels
        colors = ['#2ecc71', '#f1c40f', '#e67e22', '#e74c3c']
        
        # Create pie chart
        wedges, texts, autotexts = ax.pie(
            risk_counts, 
            labels=risk_counts.index, 
            autopct='%1.1f%%',
            startangle=90, 
            colors=colors,
            wedgeprops={'width': 0.6, 'edgecolor': 'w'}
        )
        
        # Customize text appearance
        plt.setp(autotexts, size=10, weight="bold")
        plt.setp(texts, size=12)
        
        # Equal aspect ratio ensures that pie is drawn as a circle
        ax.axis('equal')
        ax.set_title('Distribution of Risk Levels in Dataset')
        
        return fig
    else:
        # If no RiskLevel column, create an empty figure with a message
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.text(0.5, 0.5, 'No Risk Level data available', ha='center', va='center', fontsize=14)
        ax.axis('off')
        return fig


def create_correlation_heatmap(data):
    """
    Create a heatmap of correlations between features.
    
    Parameters:
    -----------
    data : pandas DataFrame
        Dataset with numeric features
        
    Returns:
    --------
    fig : matplotlib figure
        The generated figure
    """
    # Select only numeric columns
    numeric_data = data.select_dtypes(include=['int64', 'float64'])
    
    # Calculate correlation matrix
    corr_matrix = numeric_data.corr()
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Create heatmap
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', 
                linewidths=0.5, ax=ax, vmin=-1, vmax=1)
    
    # Set title
    ax.set_title('Correlation Between Gaming Behavior Features')
    
    # Adjust layout
    plt.tight_layout()
    
    return fig
