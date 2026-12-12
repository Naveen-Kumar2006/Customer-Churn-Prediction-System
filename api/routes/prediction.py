from fastapi import APIRouter
from api.schemas import CustomerData
from src.prediction.predict import predict_churn

router=APIRouter()
@router.post("/predict")
def predict(input_data:CustomerData):
    customer_input_data=input_data.model_dump()
    result=predict_churn(customer_input_data)
    return result