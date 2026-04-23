from sklearn.ensemble import IsolationForest

def train_model(df):
    print("Training model...")

    features = df[["voltage", "current", "temperature"]]

    model = IsolationForest(contamination=0.05, random_state=42)
    df["anomaly"] = model.fit_predict(features)

    # Convert values
    df["anomaly"] = df["anomaly"].map({1: 0, -1: 1})

    print("Model training complete")
    print(df["anomaly"].value_counts())

    return df