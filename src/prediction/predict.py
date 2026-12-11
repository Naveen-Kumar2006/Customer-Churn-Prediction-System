import joblib
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "best_model.joblib"

model = joblib.load(MODEL_PATH)

def predict_churn(customer_data):
    customer_df = pd.DataFrame([customer_data])
    prediction = model.predict(customer_df)[0]
    probabilities = model.predict_proba(customer_df)[0]
    churn_index = list(model.classes_).index(1)
    churn_probability = probabilities[churn_index]

    return {
        "prediction": int(prediction),
        "churn_probability": float(churn_probability),
        "result": "Churn" if prediction == 1 else "No Churn"
    }