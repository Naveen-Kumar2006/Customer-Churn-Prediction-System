from pathlib import Path
import joblib
BASE_DIR=Path(__file__).resolve().parents[2]
MODEL_PATH=BASE_DIR/"models"/"best_model.joblib"
model=joblib.load(MODEL_PATH)
def predict_churn(customer_data):
    prediction=model.predict(customer_data)
    probability=model.predict_proba(customer_data)
    return {
        "prediction": int(prediction[0]),
        "probability": float(probability[0][1])
        }