import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

def train_model(X_train, y_train, model_type='random_forest'):
    """
    Train a machine learning model for gaming addiction risk prediction.
    
    Parameters:
    -----------
    X_train : array-like
        Training features
    y_train : array-like
        Target values
    model_type : str, default='random_forest'
        Type of model to train ('random_forest' or 'logistic_regression')
        
    Returns:
    --------
    model : trained model object
    feature_importance : dict
        Dictionary of feature importance values
    """
    if model_type == 'random_forest':
        model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            class_weight='balanced'
        )
    elif model_type == 'logistic_regression':
        model = LogisticRegression(
            max_iter=1000,
            class_weight='balanced',
            random_state=42
        )
    else:
        raise ValueError("Unsupported model type. Choose 'random_forest' or 'logistic_regression'")
    
    # Train the model
    model.fit(X_train, y_train)
    
    # Extract feature importance
    if model_type == 'random_forest':
        importance = model.feature_importances_
    else:  # Logistic regression
        importance = np.abs(model.coef_[0])
    
    # Get feature names
    if hasattr(X_train, 'columns'):
        feature_names = X_train.columns
    else:
        feature_names = [f"Feature {i}" for i in range(X_train.shape[1])]
    
    # Create feature importance dictionary
    feature_importance = {name: importance[i] * 100 for i, name in enumerate(feature_names)}
    
    # Sort by importance
    feature_importance = {k: v for k, v in sorted(
        feature_importance.items(), key=lambda item: item[1], reverse=True
    )}
    
    return model, feature_importance


def predict_risk(user_data, model, preprocessor, feature_importance, top_factors=5):
    """
    Predict gaming addiction risk based on user data.
    
    Parameters:
    -----------
    user_data : pandas DataFrame
        User behavioral data
    model : trained model object
        Trained prediction model
    preprocessor : object
        Data preprocessing pipeline
    feature_importance : dict
        Dictionary of feature importance values
    top_factors : int
        Number of top contributing factors to return
        
    Returns:
    --------
    risk_score : float
        Numerical risk score (0-100)
    risk_category : str
        Risk category (Low, Moderate, High, Very High)
    contributing_factors : dict
        Top contributing factors to the risk score
    """
    # Preprocess user data
    X_user = preprocessor.transform(user_data)
    
    # Get prediction probabilities
    if hasattr(model, 'predict_proba'):
        # For classifiers that support predict_proba
        risk_probs = model.predict_proba(X_user)[0]
        # Calculate weighted risk score (0-100 scale)
        risk_classes = len(risk_probs)
        class_weights = np.linspace(0, 100, risk_classes)
        risk_score = np.sum(risk_probs * class_weights)
    else:
        # For models that don't support predict_proba
        prediction = model.predict(X_user)[0]
        # Map prediction to score (based on expected classes)
        risk_score = prediction * 33.3  # Assuming 0, 1, 2 for low, medium, high
    
    # Determine risk category
    if risk_score < 25:
        risk_category = "Low"
    elif risk_score < 50:
        risk_category = "Moderate"
    elif risk_score < 75:
        risk_category = "High"
    else:
        risk_category = "Very High"
    
    # Get feature values from user data
    user_values = {}
    for feature in feature_importance:
        if feature in user_data.columns:
            user_values[feature] = user_data[feature].values[0]
    
    # Determine contributing factors based on feature importance and user values
    contributing_factors = {}
    
    # Get feature values after preprocessing
    for i, feature in enumerate(feature_importance.keys()):
        importance = feature_importance[feature]
        if feature in user_values:
            # Simple heuristic to estimate contribution
            contributing_factors[feature] = importance
    
    # Return top contributing factors
    top_factors_dict = {k: v for k, v in sorted(
        contributing_factors.items(), key=lambda item: item[1], reverse=True
    )[:top_factors]}
    
    return risk_score, risk_category, top_factors_dict
