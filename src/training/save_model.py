import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BASE_DIR / "models"

def save_model(model, filename="best_model.joblib"):
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    model_path = MODEL_DIR / filename
    joblib.dump(model, model_path)
    print(f"Model saved successfully: {model_path}")

    return model_path