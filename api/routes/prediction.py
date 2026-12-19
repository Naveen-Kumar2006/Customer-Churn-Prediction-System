from fastapi import APIRouter,HTTPException
from api.schemas import CustomerData,PredictionResponse
from src.prediction.predict import predict_churn

router=APIRouter()
@router.post("/predict",response_model=PredictionResponse)
def predict(input_data:CustomerData):
    try:
        customer_input_data=input_data.model_dump()
        result=predict_churn(customer_input_data)
        return result
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"Prediction failed :{str(e)}")