import pandas as pd
import numpy as np
import random

def save_data(data, filename='gaming_data.csv'):
    """
    Save data to a CSV file.
    
    Parameters:
    -----------
    data : pandas DataFrame
        Data to save
    filename : str
        Name of the file to save to
    """
    data.to_csv(filename, index=False)
    return filename


def load_data(filename='gaming_data.csv'):
    """
    Load data from a CSV file.
    
    Parameters:
    -----------
    filename : str
        Name of the file to load from
        
    Returns:
    --------
    data : pandas DataFrame
        Loaded data
    """
    try:
        data = pd.read_csv(filename)
        return data
    except FileNotFoundError:
        return None


def create_example_dataset(n_samples=500):
    """
    Create a synthetic dataset for demonstration purposes.
    
    Parameters:
    -----------
    n_samples : int
        Number of samples to generate
        
    Returns:
    --------
    data : pandas DataFrame
        Generated dataset
    """
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Initialize empty dataframe
    data = pd.DataFrame()
    
    # Generate features
    data['Age'] = np.random.randint(12, 65, n_samples)
    data['Gender'] = np.random.choice(['Male', 'Female', 'Other'], n_samples, p=[0.7, 0.25, 0.05])
    data['DailyGamingHours'] = np.clip(np.random.normal(3, 2, n_samples), 0, 16)
    data['WeeklyGamingHours'] = data['DailyGamingHours'] * np.random.uniform(5, 7, n_samples)
    data['LateNightGaming'] = np.random.randint(0, 8, n_samples)
    data['NeglectResponsibilities'] = np.random.randint(0, 11, n_samples)
    data['SocialLifeImpact'] = np.random.randint(0, 11, n_samples)
    data['PhysicalActivity'] = np.clip(np.random.normal(4, 3, n_samples), 0, 20)
    data['SleepHours'] = np.clip(np.random.normal(7, 1.5, n_samples), 3, 12)
    data['MoodSwings'] = np.random.randint(0, 11, n_samples)
    
    # Generate gaming types
    game_types = ['FPS', 'MOBA', 'RPG', 'MMO', 'Strategy', 'Sports', 'Casual', 'Puzzle']
    
    def generate_game_types():
        num_types = np.random.randint(1, 4)
        selected_types = random.sample(game_types, num_types)
        return ', '.join(selected_types)
    
    data['GamingTypes'] = [generate_game_types() for _ in range(n_samples)]
    data['InGamePurchases'] = np.clip(np.random.exponential(20, n_samples), 0, 500)
    
    # Calculate risk score based on features
    # This is a simplified heuristic for demonstration
    risk_score = (
        0.3 * data['DailyGamingHours'] / 16 +
        0.2 * data['LateNightGaming'] / 7 +
        0.15 * data['NeglectResponsibilities'] / 10 +
        0.15 * data['SocialLifeImpact'] / 10 +
        0.1 * (1 - data['PhysicalActivity'] / 20) +
        0.1 * data['MoodSwings'] / 10
    ) * 100
    
    # Adjust risk score based on additional factors
    # Adjust for MMO games which tend to be more addictive
    data['risk_score'] = risk_score
    data.loc[data['GamingTypes'].str.contains('MMO'), 'risk_score'] += 10
    data.loc[data['InGamePurchases'] > 100, 'risk_score'] += 5
    data.loc[data['SleepHours'] < 6, 'risk_score'] += 5
    
    # Clip risk score to 0-100 range
    data['risk_score'] = np.clip(data['risk_score'], 0, 100)
    
    # Convert risk score to risk level
    bins = [0, 25, 50, 75, 100]
    labels = ['Low', 'Moderate', 'High', 'Very High']
    data['RiskLevel'] = pd.cut(data['risk_score'], bins=bins, labels=labels)
    
    # Drop risk_score as it was just for generation
    data = data.drop(columns=['risk_score'])
    
    return data


def calculate_addiction_metrics(user_data):
    """
    Calculate various metrics related to gaming addiction from user data.
    
    Parameters:
    -----------
    user_data : pandas DataFrame
        User behavioral data
        
    Returns:
    --------
    metrics : dict
        Dictionary of calculated metrics
    """
    metrics = {}
    
    if 'WeeklyGamingHours' in user_data.columns:
        weekly_hours = user_data['WeeklyGamingHours'].values[0]
        metrics['percentage_week'] = (weekly_hours / 168) * 100
    
    if 'SleepHours' in user_data.columns:
        sleep_hours = user_data['SleepHours'].values[0]
        metrics['sleep_deficit'] = max(0, 8 - sleep_hours)
    
    if 'PhysicalActivity' in user_data.columns and 'WeeklyGamingHours' in user_data.columns:
        physical_activity = user_data['PhysicalActivity'].values[0]
        weekly_hours = user_data['WeeklyGamingHours'].values[0]
        metrics['activity_ratio'] = physical_activity / max(1, weekly_hours)
    
    return metrics
