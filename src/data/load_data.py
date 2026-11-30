import pandas as pd
from pathlib import Path
def load_data(file_path):
    if not Path(file_path).exists():
        raise FileNotFoundError(f"Dataset not found:{file_path}")
    df=pd.read_csv(file_path)
    print("Dataset loaded SUCESSFULLY")
    print(f"Shape:{df.shape}")
    return df