import pandas as pd

def load_data(path="data/ev_data.csv"):
    df = pd.read_csv(path)
    print("Data Loaded")
    print(df.head())
    return df