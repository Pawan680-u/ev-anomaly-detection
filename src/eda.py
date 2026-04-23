import matplotlib.pyplot as plt
import seaborn as sns

def perform_eda(df):
    print("Performing EDA...")

    # Temperature trend
    plt.figure()
    plt.plot(df["temperature"])
    plt.title("Temperature vs Time")
    plt.xlabel("Index")
    plt.ylabel("Temperature")
    plt.show()

    # Voltage trend
    plt.figure()
    plt.plot(df["voltage"])
    plt.title("Voltage vs Time")
    plt.xlabel("Index")
    plt.ylabel("Voltage")
    plt.show()

    # Correlation heatmap
    sns.heatmap(df[["voltage","current","temperature"]].corr(), annot=True)
    plt.title("Feature Correlation")
    plt.show()