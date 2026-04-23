from src.data_generator import generate_data
from src.data_loader import load_data
from src.preprocessing import clean_data
from src.eda import perform_eda
from src.model import train_model
from src.visualize import plot_anomalies
import os

def main():
    print("Starting EV Anomaly Detection Pipeline...\n")

    # Step 1: Generate Data
    generate_data()

    # Step 2: Load Data
    df = load_data()

    # Step 3: Clean Data
    df = clean_data(df)

    # Step 4: EDA
    perform_eda(df)

    # Step 5: Train Model
    df = train_model(df)

    # Step 6: Visualization
    plot_anomalies(df)

    # Step 7: Save Output
    os.makedirs("outputs", exist_ok=True)
    df[df["anomaly"] == 1].to_csv("outputs/detected_anomalies.csv", index=False)

    print("\nPipeline Completed Successfully!")
    print("Output saved in outputs/detected_anomalies.csv")

if __name__ == "__main__":
    main()