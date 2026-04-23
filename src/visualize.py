import matplotlib.pyplot as plt

def plot_anomalies(df):
    print("Visualizing anomalies...")

    plt.figure()
    plt.scatter(df.index, df["temperature"], c=df["anomaly"])
    plt.title("Anomaly Detection (Temperature)")
    plt.xlabel("Index")
    plt.ylabel("Temperature")
    plt.show()