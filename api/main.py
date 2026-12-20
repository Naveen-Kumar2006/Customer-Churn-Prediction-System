from fastapi import FastAPI
from api.routes.prediction import router
from src.config.settings import APP_NAME,APP_DESCRIPTION,APP_VERSION
app=FastAPI(title=APP_NAME,
            description=APP_DESCRIPTION,
            version=APP_VERSION)
app.include_router(router)
@app.get("/")
def home():
    return {"Message":"Hi from ML MODEL"}

@app.get("/health_check")
def health():
    return {"status": "healthy"}

@app.get("/model-info")
def model_info():
    return {
        "model_name": "RandomForestClassifier",
        "model_version": "1.0.0",
        "framework": "scikit-learn"
    }