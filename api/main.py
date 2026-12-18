from fastapi import FastAPI
from api.routes.prediction import router
app=FastAPI(title="Customer Churn Prediction API",
            description="API for predicting customer churn using Machine Learning",
            version="1.0.0")
app.include_router(router)
@app.get("/")
def home():
    return {"Message":"Hi from ML MODEL"}

@app.get('/health_check')
def health():
    return {"Message:""I have good health" }

@app.get("/model-info")
def model_info():
    return {
        "model_name": "RandomForestClassifier",
        "model_version": "1.0.0",
        "framework": "scikit-learn"
    }