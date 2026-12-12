from fastapi import FastAPI
from api.routes.prediction import router
app=FastAPI(title="Customer Churn Prediction API",
            description="API for predicting customer churn using Machine Learning",
            version="1.0.0")
app.include_router(router)
@app.get("/")
def home():
    return {"Message":"Hi from ML MODEL"}