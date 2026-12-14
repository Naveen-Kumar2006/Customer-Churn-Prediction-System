# Customer Churn Prediction System

A Machine Learning project that predicts whether a telecom customer is likely to leave a service provider using customer demographic, service usage, and billing information.

This project follows a modular ML engineering architecture, integrating data preprocessing, feature selection, model training, evaluation, model persistence, and REST API development using FastAPI.

## Project Overview

Customer churn is an important business problem in the telecommunications industry. Identifying customers who are likely to discontinue their services helps businesses take proactive customer retention measures.

This project uses the IBM Telco Customer Churn dataset to develop a classification model that predicts customer churn.

### Key Features

- Data loading, cleaning, and validation.
- Exploratory Data Analysis (EDA).
- Numerical feature scaling and categorical encoding.
- Feature selection using SelectKBest.
- Random Forest classification.
- Model evaluation using classification metrics.
- Model persistence using Joblib.
- REST API development using FastAPI.
- Input validation using Pydantic.
- Automated API testing using Pytest.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Deep Learning Experiments | TensorFlow |
| Gradient Boosting Experiments | XGBoost |
| Data Visualization | Matplotlib, Seaborn |
| Backend Framework | FastAPI |
| Model Persistence | Joblib |
| API Testing | Pytest, HTTPX |
| Dependency Management | uv |

## Machine Learning Workflow

The project follows a structured machine learning pipeline:

1. **Data Loading:** Load the raw customer churn dataset.
2. **Data Cleaning:** Remove unnecessary columns, handle missing values, and clean categorical values.
3. **Data Validation:** Inspect missing values, duplicate records, data types, and target distribution.
4. **Data Preparation:** Separate input features and target variable, followed by stratified train-test splitting.
5. **Preprocessing:** Apply StandardScaler to numerical features and OneHotEncoder to categorical features.
6. **Feature Selection:** Select relevant features using SelectKBest with the ANOVA F-test.
7. **Model Training:** Train a Random Forest classifier.
8. **Model Evaluation:** Evaluate model performance using accuracy, precision, recall, F1-score, and confusion matrix.
9. **Model Persistence:** Save the trained ML pipeline using Joblib.
10. **Prediction API:** Integrate the trained model with FastAPI to provide real-time predictions.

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

The model identifies approximately 62% of actual churn customers in the test dataset.

**Note:** These are the current experimental results. Further improvements can be explored through hyperparameter tuning, feature engineering, and model optimization.

## Project Structure

```text
Customer-Churn-Prediction-System/
│
├── api/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   │
│   └── routes/
│       ├── __init__.py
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
├── .gitignore
├── config.py
├── pyproject.toml
├── requirements.txt
├── uv.lock
├── validate_dataset.py
└── README.md
```

## Installation and Setup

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

This installs the runtime, development, and ML experimentation dependencies.

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## Running the API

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

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome endpoint |
| POST | `/predict` | Predict customer churn |

## Prediction API

The `/predict` endpoint accepts customer information in JSON format.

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

### Prediction Interpretation

| Prediction | Meaning |
|---|---|
| 0 | No Churn |
| 1 | Churn |

The `churn_probability` represents the model's estimated probability that the customer belongs to the churn class.

## Running Automated Tests

This project uses Pytest to validate API functionality.

Run the tests using:

```bash
uv run pytest -v
```

The automated tests cover:

- Home endpoint response.
- Successful customer churn prediction.
- Invalid customer input.
- Missing required input fields.

## Dependency Management

This project uses **uv** for Python dependency management.

Dependencies are organized into three groups:

| Group | Purpose |
|---|---|
| Runtime | Libraries required for the application and ML prediction pipeline |
| Dev | Testing dependencies |
| ML-dev | Libraries for ML experimentation and visualization |

Important dependency files:

- `pyproject.toml` — Project configuration and dependency declarations.
- `uv.lock` — Locked dependency versions.
- `requirements.txt` — Pip-compatible dependency export.

## Future Improvements

- Hyperparameter optimization.
- Improve churn-class recall and F1-score.
- Probability calibration.
- Model monitoring and experiment tracking.
- Docker containerization.
- Cloud deployment.
- CI/CD integration.

## Author

**Naveen Kumar T**

B.Tech – Artificial Intelligence and Data Science

- GitHub: [Naveen-Kumar2006](https://github.com/Naveen-Kumar2006)
- LinkedIn: [Naveen Kumar T](https://linkedin.com/in/naveen-kumar-t-37a920350)

---

If you find this project useful, consider giving the repository a ⭐.