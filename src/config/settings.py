import os
from dotenv import load_dotenv
load_dotenv()
APP_NAME = os.getenv(
    "APP_NAME",
    "Customer Churn Prediction API"
)
APP_DESCRIPTION = os.getenv(
    "APP_DESCRIPTION",
    "API for predicting customer churn using Machine Learning"
)
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")