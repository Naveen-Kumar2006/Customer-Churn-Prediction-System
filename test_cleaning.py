from src.data.load_data import load_data
from src.preprocessing.data_cleaning import clean_data
file_path = "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
df = load_data(file_path)
cleaned_df = clean_data(df)
print("Final shape:", cleaned_df.shape)
print("Total missing values:", cleaned_df.isnull().sum().sum())
print("TotalCharges data type:", cleaned_df["TotalCharges"].dtype)