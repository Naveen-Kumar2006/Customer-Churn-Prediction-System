from src.preprocessing.data_cleaning import clean_data
from src.data.load_data import load_data
df=load_data(r"C:\Users\mrgnk\OneDrive\Desktop\customer-churn\data\raw\WA_Fn-UseC_-Telco-Customer-Churn.csv")
cleaned_df=clean_data(df)
print("Cleaned dataset")
print(cleaned_df.info())
print("shape")
print(cleaned_df.shape)