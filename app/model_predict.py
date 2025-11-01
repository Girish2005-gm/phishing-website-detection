# app/model_predict.py
import joblib
import pandas as pd
from app.feature_extraction import extract_features

# Load the trained model once
model = joblib.load("app/model/xgb_model.joblib")

def predict_url(url: str) -> str:
    """Predict whether a URL is phishing or legitimate."""
    # Extract features from the URL
    features = extract_features(url)
    df = pd.DataFrame([features])

    # Get prediction (0 = Legitimate, 1 = Phishing)
    pred = model.predict(df)[0]

    # Apply custom logic for higher confidence in some cases
    if features.get("IpAddress", 0) == 1 or features.get("NumSensitiveWords", 0) > 0 or features.get("NoHttps", 0) == 1:
        prediction = "Phishing Website (suspicious pattern)"
    else:
        prediction = "Phishing Website" if pred == 1 else "Legitimate Website"

    return prediction
