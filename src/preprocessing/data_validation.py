def data_validate(df):
    print("DATASET IS LOADED AND NOW IN VALIDATION STEP")
    print(f"1.Dataset shape: {df.shape}")
    print(f"2.Missing values:{df.isnull().sum()}")
    print(f"3.Duplicate Records:{df.duplicated().sum()}")
    print(f"4.Data Types:{df.dtypes}")
    print(f"5.Target Distribution:{df["Churn"].value_counts()}")
