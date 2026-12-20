from fastapi.testclient import TestClient
from api.main import app
client=TestClient(app)
sample_customer = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 12,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "DSL",
    "OnlineSecurity": "No",
    "OnlineBackup": "Yes",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 65.5,
    "TotalCharges": 786.0
}

def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Message": "Hi from ML MODEL"}


def test_predict_endpoint():
    response = client.post("/predict", json=sample_customer)
    assert response.status_code == 200
    result = response.json()

    assert result["prediction"] in [0,1]
    assert 0 <= result["churn_probability"] <= 1
    assert result["result"] in ["Churn", "No Churn"]


def test_invalid_customer_input():
    invalid_customer = sample_customer.copy()
    invalid_customer["gender"] = "Unknown"

    response = client.post("/predict", json=invalid_customer)
    assert response.status_code == 422


def test_missing_customer_field():
    incomplete_customer = sample_customer.copy()
    incomplete_customer.pop("gender")

    response = client.post("/predict", json=incomplete_customer)
    assert response.status_code == 422

def test_health_endpoint():
    response=client.get("/health_check")
    assert response.status_code==200
    assert response.json()=={"status":"healthy"}

def test_model_info_endpoint():
    response=client.get("/model-info")
    assert response.status_code==200
    assert response.json()=={"model_name":"RandomForestClassifier","model_version":"1.0.0","framework":"scikit-learn"}

def test_prediction_server_error(monkeypatch):
    def mock_predict_churn(customer_data):
        raise Exception("Prediction Failed")
        monkeypatch.setattr("api.routes.prediction.prediction_churn",mock_predict_churn)
        response=client.post("/predict",json=sample_customer)
        assert response.status_code == 500
        assert response.json() == {"detail": "An unexpected error occurred during prediction."}