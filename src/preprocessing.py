def clean_data(df):
    print("Cleaning data...")

    df = df.drop_duplicates()
    df = df.ffill()

    return df