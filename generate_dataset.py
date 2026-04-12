import pandas as pd
import numpy as np

np.random.seed(42)


date_range = pd.date_range(start="2023-01-01", end="2023-12-31 23:00:00", freq="h")

data = pd.DataFrame()
data["timestamp"] = date_range

hours = data["timestamp"].dt.hour

base = (
    100
    + 50 * np.sin((hours / 24) * 2 * np.pi)   # daily cycle
    + 20 * np.random.randn(len(data))         # noise
)

evening_peak = np.where((hours >= 18) & (hours <= 22), 50, 0)


morning_peak = np.where((hours >= 6) & (hours <= 9), 30, 0)

data["Consumption"] = base + evening_peak + morning_peak

# Ensure positive values
data["Consumption"] = data["Consumption"].clip(lower=20)


data.to_csv("data/energy.csv", index=False)

print("Dataset generated successfully!")
print(data.head())