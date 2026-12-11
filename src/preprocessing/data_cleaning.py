import pandas as pd

def clean_data(df):
    df = df.copy()
    df.columns = df.columns.str.strip()
    print("Start cleaning")
    df = df.drop(columns=["customerID"])
    categorical_columns = df.select_dtypes(include=["object", "str"]).columns
    for col in categorical_columns:
        df[col] = df[col].str.strip()
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )
    df["TotalCharges"] = df["TotalCharges"].fillna(0)
    print("Cleaning completed")
    return df