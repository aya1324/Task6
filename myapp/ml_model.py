# myapp/ml_model.py
import joblib
import os
from django.conf import settings

# Path to your saved Random Forest model
MODEL_PATH = os.path.join(settings.BASE_DIR, 'RFModel.pkl')

# Load the model
rf_model = joblib.load(MODEL_PATH)

def predict(features):
    """
    features: list of input features [[f1, f2, ...]]
    Returns model prediction
    """
    return rf_model.predict(features)