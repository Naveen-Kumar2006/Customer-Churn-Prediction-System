from src.data.load_data import load_data
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent
DATA_PATH=(BASE_DIR/"data"/"raw"/"WA_Fn-UseC_-Telco-Customer-Churn.csv")
df=load_data(DATA_PATH)
print(df.head())
print(df.info())