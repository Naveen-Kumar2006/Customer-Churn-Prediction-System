# Customer Churn Prediction System

An end-to-end Machine Learning application that predicts whether a telecom customer is likely to leave a service provider based on demographic information, service usage, and billing details.

The project follows a modular ML engineering architecture, integrating data preprocessing, feature selection, model training, evaluation, model persistence, REST API development, automated testing, and Docker containerization.

## Project Overview

Customer churn is an important business problem in the telecommunications industry. Identifying customers who are likely to discontinue their services enables businesses to take proactive customer retention measures.

This project uses the IBM Telco Customer Churn dataset to develop a classification model that predicts customer churn.

The trained machine learning pipeline is integrated with FastAPI and packaged using Docker, providing a reproducible environment for making customer churn predictions.

### Key Features

- Data loading, cleaning, and validation.
- Exploratory Data Analysis (EDA).
- Numerical feature scaling and categorical encoding.
- Feature selection using SelectKBest.
- Random Forest classification.
- Model evaluation using classification metrics.
- Model persistence using Joblib.
- REST API development using FastAPI.
- Input and response validation using Pydantic.
- Automated API testing using Pytest.
- Environment-based application configuration.
- Docker containerization.
- Docker Compose application management.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.12 |
| Data Manipulation | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Deep Learning Experiments | TensorFlow |
| Gradient Boosting Experiments | XGBoost |
| Data Visualization | Matplotlib, Seaborn |
| Backend Framework | FastAPI |
| API Server | Uvicorn |
| Data Validation | Pydantic |
| Model Persistence | Joblib |
| API Testing | Pytest, HTTPX |
| Dependency Management | uv |
| Environment Configuration | python-dotenv |
| Containerization | Docker |
| Container Management | Docker Compose |
| Version Control | Git, GitHub |

## Machine Learning Workflow

The project follows a structured machine learning pipeline.

1. **Data Loading:** Load the IBM Telco Customer Churn dataset.

2. **Data Cleaning:** Remove unnecessary columns, handle missing values, convert data types, and clean categorical values.

3. **Data Validation:** Inspect missing values, duplicate records, data types, and target distribution.

4. **Data Preparation:** Separate input features and target variable, followed by stratified train-test splitting.

5. **Preprocessing:** Apply StandardScaler to numerical features and OneHotEncoder to categorical features.

6. **Feature Selection:** Select relevant features using SelectKBest with the ANOVA F-test.

7. **Model Training:** Train a Random Forest classifier.

8. **Model Evaluation:** Evaluate model performance using accuracy, precision, recall, F1-score, and confusion matrix.

9. **Model Persistence:** Save the complete trained ML pipeline using Joblib.

10. **API Integration:** Integrate the trained model with FastAPI to provide customer churn predictions.

11. **Containerization:** Package the application and its dependencies using Docker.

12. **Testing:** Validate API functionality using automated Pytest test cases.

## Model Performance

The current Random Forest classifier achieved the following results on the test dataset.

| Metric | Score |
|---|---:|
| Accuracy | 76.44% |
| Macro F1-score | 71% |
| Weighted F1-score | 77% |
| Churn Precision | 55% |
| Churn Recall | 62% |
| Churn F1-score | 58% |

### Confusion Matrix

```text
[[844 191]
 [141 233]]
```

### Performance Interpretation

- **True Negatives:** 844 customers correctly predicted as No Churn.
- **False Positives:** 191 customers incorrectly predicted as Churn.
- **False Negatives:** 141 customers incorrectly predicted as No Churn.
- **True Positives:** 233 customers correctly predicted as Churn.

The model identifies approximately 62% of actual churn customers in the test dataset.

**Note:** These are the current experimental results. Further improvements can be explored through hyperparameter tuning, feature engineering, and probability calibration.

## Project Structure

```text
Customer-Churn-Prediction-System/
│
├── api/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── routes/
│       └── prediction.py
│
├── data/
│   └── raw/
│       └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── models/
│   └── best_model.joblib
│
├── notebooks/
│   ├── data_exploration.ipynb
│   ├── modeling.ipynb
│   └── ann_modeling.ipynb
│
├── src/
│   ├── config/
│   │   └── settings.py
│   │
│   ├── data/
│   │   ├── load_data.py
│   │   └── prepare_data.py
│   │
│   ├── evaluation/
│   │   └── evaluate.py
│   │
│   ├── features/
│   │   └── feature_selection.py
│   │
│   ├── prediction/
│   │   └── predict.py
│   │
│   ├── preprocessing/
│   │   ├── data_cleaning.py
│   │   ├── data_validation.py
│   │   └── preprocessor.py
│   │
│   └── training/
│       ├── train.py
│       └── save_model.py
│
├── test/
│   └── test_api.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
├── uv.lock
├── validate_dataset.py
└── README.md
```

## Installation and Setup

### Prerequisites

Make sure the following tools are installed:

- Python 3.12
- Git
- uv

### 1. Clone the Repository

```bash
git clone https://github.com/Naveen-Kumar2006/Customer-Churn-Prediction-System.git

cd Customer-Churn-Prediction-System
```

### 2. Install uv

If uv is not installed:

```bash
pip install uv
```

### 3. Install Project Dependencies

```bash
uv sync --all-groups
```

This installs the runtime, development, and ML experimentation dependencies declared in the project configuration.

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## Environment Configuration

The application uses environment variables to manage application configuration.

Create a `.env` file in the project root.

```env
APP_NAME="Customer Churn Prediction API"
APP_DESCRIPTION="API for predicting customer churn using Machine Learning"
APP_VERSION="1.0.0"
ENVIRONMENT="development"
```

A `.env.example` file is provided as a template.

**Important:** Do not commit your actual `.env` file to GitHub. Keep sensitive configuration out of version control.

## Running the API Locally

Start the FastAPI application:

```bash
uv run uvicorn api.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

### API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open:

```text
http://127.0.0.1:8000/docs
```

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome endpoint |
| GET | `/health_check` | Check application health |
| GET | `/model-info` | Retrieve model information |
| POST | `/predict` | Predict customer churn |

## Prediction API

The `/predict` endpoint accepts customer information in JSON format and returns the predicted churn class along with its estimated probability.

### Example Request

```json
{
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
```

### Example Response

```json
{
    "prediction": 0,
    "churn_probability": 0.16,
    "result": "No Churn"
}
```

*The response above is illustrative. Actual predictions and probabilities depend on the trained model.*

### Prediction Interpretation

| Prediction | Meaning |
|---|---|
| 0 | No Churn |
| 1 | Churn |

The `churn_probability` represents the model's estimated probability that the customer belongs to the churn class.

## Running Automated Tests

This project uses Pytest to validate API functionality.

Run the test suite:

```bash
uv run pytest -v
```

The current automated test suite contains seven tests covering:

- Home endpoint response.
- Successful customer churn prediction.
- Invalid customer input.
- Missing required input fields.
- Health endpoint.
- Model information endpoint.
- Prediction server error handling.

Latest verified test result:

```text
7 passed
```

## Docker Deployment

The application is containerized using Docker to provide a consistent execution environment.

### Prerequisites

Install:

- Docker Desktop
- Docker Compose

### 1. Configure Environment Variables

Create the `.env` file using `.env.example` as a reference.

### 2. Build and Start the Container

Run:

```bash
docker compose up -d --build
```

This command builds the Docker image and starts the application container in detached mode.

### 3. Check Container Status

```bash
docker compose ps
```

### 4. View Container Logs

```bash
docker compose logs churn-api
```

### 5. Verify Environment Variables

```bash
docker compose exec churn-api printenv APP_NAME

docker compose exec churn-api printenv ENVIRONMENT
```

### 6. Access the Containerized API

Open the Swagger documentation:

```text
http://localhost:8000/docs
```

The API is accessible through port `8000`.

### 7. Stop the Container

```bash
docker compose down
```

## Dependency Management

This project uses **uv** for Python dependency management.

Dependencies are organized into groups:

| Group | Purpose |
|---|---|
| Runtime | Libraries required for the application and ML prediction pipeline |
| Dev | Testing and development dependencies |
| ML-dev | Libraries for ML experimentation and visualization |

Important dependency files:

- `pyproject.toml` — Project configuration and dependency declarations.
- `uv.lock` — Locked dependency versions.
- `requirements.txt` — Pip-compatible dependency export.

## Limitations

- The current model achieves approximately 62% recall for the churn class.
- The model may incorrectly classify some customers.
- Predicted probabilities should not be interpreted as guaranteed outcomes.
- The model is trained using a historical telecom customer dataset.
- Model performance may change when applied to different customer populations.

## Future Improvements

- Hyperparameter optimization.
- Improve churn-class recall and F1-score.
- Probability calibration.
- Model version management.
- Model monitoring and experiment tracking.
- GitHub Actions CI/CD integration.
- Cloud deployment.
- Production logging and monitoring.

## Author

**Naveen Kumar T**

B.Tech – Artificial Intelligence and Data Science

- GitHub: https://github.com/Naveen-Kumar2006
- LinkedIn: https://linkedin.com/in/naveen-kumar-t-37a920350

---

If you find this project useful, consider giving the repository a ⭐.