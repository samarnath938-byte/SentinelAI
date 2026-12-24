import joblib
import pandas as pd
from pathlib import Path
from features import extract_features
# Load trained model
MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "phishing_model.pkl"
)

saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
feature_columns = saved_data["features"]
def detect_phishing(url):
 # Extract URL features
    features = extract_features(url)

    # Arrange features in training order
    input_data = pd.DataFrame(
        [[features[column] for column in feature_columns]],
        columns=feature_columns
    )

    # Predict URL classification
    prediction = int(model.predict(input_data)[0])

    # Calculate phishing probability
    probabilities = model.predict_proba(input_data)[0]

    phishing_index = list(model.classes_).index(0)

    risk_score = round(
        float(probabilities[phishing_index]) * 100
    )

    if prediction == 0:
        status = "Potentially Phishing"
        reasons = [
            "Machine learning model detected phishing indicators"
        ]
    else:
        status = "Likely Safe"
        reasons = [
            "Machine learning model classified this URL as legitimate"
        ]

    return {
        "url": url,
        "status": status,
        "risk_score": risk_score,
        "reasons": reasons
    }
