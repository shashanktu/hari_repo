import joblib
import numpy as np

# Load model once
model = joblib.load("models/lightgbm_model.pkl")

def predict_crop(N, P, K, temp, humidity, ph, rainfall):
    features = np.array([[N, P, K, temp, humidity, ph, rainfall]])
    prediction = model.predict(features)
    return prediction[0]
