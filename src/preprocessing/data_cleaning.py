import pandas as pd
def clean_data(df):
    df=df.copy()
    print("start cleaning")
    df.drop(columns=["customerID"],inplace=True)
    df["TotalCharges"]=pd.to_numeric(df["TotalCharges"],errors="coerce")
    df["TotalCharges"] = df["TotalCharges"].fillna(0)
    print("cleaned")
    return df