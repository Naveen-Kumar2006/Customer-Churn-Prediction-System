from src.data.load_data import load_data
df=load_data(r"C:\Users\mrgnk\OneDrive\Desktop\customer-churn\data\raw\WA_Fn-UseC_-Telco-Customer-Churn.csv")
print(df.head())
print(df.info())