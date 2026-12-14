from src.data.load_data import load_data
from src.preprocessing.data_validation import data_validate

df=load_data(r"C:\Users\mrgnk\OneDrive\Desktop\customer-churn\data\raw\WA_Fn-UseC_-Telco-Customer-Churn.csv")
data_validate(df)