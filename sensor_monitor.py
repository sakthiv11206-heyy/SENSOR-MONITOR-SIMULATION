import pandas as pd

data = pd.read_csv("practice-data.csv")

print("Sensor Monitor Simulation")
print("-" * 80)

for _, row in data.iterrows():
    result = "ALERT" if row["value"] > row["threshold"] else "NORMAL"

    print(
        f"{row['sample_id']} | "
        f"{row['sensor']} | "
        f"Value={row['value']} | "
        f"Threshold={row['threshold']} | "
        f"{result}"
    )
