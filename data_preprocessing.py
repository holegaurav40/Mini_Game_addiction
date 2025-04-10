import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def preprocess_data(data, target_column='RiskLevel'):
    """
    Preprocess the gaming behavior data for machine learning.
    
    Parameters:
    -----------
    data : pandas DataFrame
        Raw data containing gaming behavior metrics
    target_column : str
        Name of the target column
        
    Returns:
    --------
    X : processed feature matrix
    y : target values
    preprocessor : sklearn ColumnTransformer
        Fitted preprocessor for transforming new data
    """
    # Check if target column exists
    if target_column not in data.columns:
        raise ValueError(f"Target column '{target_column}' not found in the dataset")
    
    # Drop rows with missing values
    data = data.dropna()
    
    # Separate features and target
    X = data.drop(columns=[target_column])
    y = data[target_column]
    
    # Identify numeric and categorical columns
    numeric_features = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_features = X.select_dtypes(include=['object', 'category']).columns.tolist()
    
    # Create preprocessing pipelines
    numeric_transformer = Pipeline(steps=[
        ('scaler', StandardScaler())
    ])
    
    categorical_transformer = Pipeline(steps=[
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])
    
    # Create column transformer
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ]
    )
    
    # Fit and transform the data
    X_processed = preprocessor.fit_transform(X)
    
    # Convert target to numeric if it's categorical
    if y.dtype == 'object' or y.dtype.name == 'category':
        risk_mapping = {'Low': 0, 'Moderate': 1, 'High': 2, 'Very High': 3}
        # Check if all values in y are in the mapping
        if set(y) <= set(risk_mapping.keys()):
            y = y.map(risk_mapping)
        else:
            # For any other categorical target, just convert to numeric
            y = pd.factorize(y)[0]
    
    return X_processed, y, preprocessor


def extract_features_from_text(text_data):
    """
    Extract features from text fields like game types.
    
    Parameters:
    -----------
    text_data : str
        Text containing game types or other categorical data
        
    Returns:
    --------
    features : dict
        Dictionary of extracted features
    """
    # Initialize features
    features = {
        'has_mmo': 0,
        'has_fps': 0,
        'has_rpg': 0,
        'has_moba': 0,
        'has_strategy': 0,
        'has_casual': 0,
        'game_type_count': 0
    }
    
    if not isinstance(text_data, str):
        return features
    
    # Check for specific game types
    game_types = [g.strip().lower() for g in text_data.split(',')]
    features['game_type_count'] = len(game_types)
    
    # Check for specific genres
    if any('mmo' in g for g in game_types):
        features['has_mmo'] = 1
    
    if any(g in ['fps', 'shooter'] for g in game_types):
        features['has_fps'] = 1
        
    if any('rpg' in g for g in game_types):
        features['has_rpg'] = 1
        
    if any(g in ['moba', 'battle arena'] for g in game_types):
        features['has_moba'] = 1
        
    if any(g in ['strategy', 'rts', 'turn-based'] for g in game_types):
        features['has_strategy'] = 1
        
    if any(g in ['casual', 'puzzle', 'mobile'] for g in game_types):
        features['has_casual'] = 1
    
    return features
