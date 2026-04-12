
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. LOAD DATA

data = pd.read_csv("data/energy.csv")

# Convert timestamp
data["timestamp"] = pd.to_datetime(data["timestamp"])
data = data.set_index("timestamp")


# 2. FEATURE ENGINEERING

data["hour"] = data.index.hour
data["day"] = data.index.dayofweek

# Lag features (VERY IMPORTANT)
data["lag_1"] = data["Consumption"].shift(1)
data["lag_2"] = data["Consumption"].shift(2)
data["lag_3"] = data["Consumption"].shift(3)

# Rolling features
data["rolling_mean_3"] = data["Consumption"].rolling(3).mean()

# Drop missing values
data = data.dropna()

# 3. DEFINE FEATURES & TARGET


X = data[[
    "hour",
    "day",
    "lag_1",
    "lag_2",
    "lag_3",
    "rolling_mean_3"
]]

y = data["Consumption"]

# 4. SCALE DATA

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 5. TRAIN TEST SPLIT


X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, shuffle=False
)

# 6. MODEL TRAINING


model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)


# 7. PREDICTIONS

predictions = model.predict(X_test)


# 8. EVALUATION


mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\n===== MODEL PERFORMANCE =====")
print("MAE :", mae)
print("RMSE:", rmse)
print("R2  :", r2)

print("y_test shape:", y_test.shape)
print("predictions shape:", predictions.shape)

print("y_test sample:", y_test[:5])
print("predictions sample:", predictions[:5])

# 9. VISUALIZATION

import os
import matplotlib.pyplot as plt
import numpy as np

# -----------------------------
# CREATE OUTPUT FOLDER
# -----------------------------
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# CONVERT DATA SAFELY
# -----------------------------
y_true = np.array(y_test)
y_pred = np.array(predictions)

# -----------------------------
# LIMIT DATA (PRO LOOK)
# -----------------------------
n = min(200, len(y_true))  # show only 200 points max

y_true = y_true[:n]
y_pred = y_pred[:n]

# -----------------------------
# PROFESSIONAL STYLE
# -----------------------------
plt.style.use("seaborn-v0_8-darkgrid")

plt.figure(figsize=(14,6))

plt.plot(y_true, label="Actual Consumption", color="#1f77b4", linewidth=2)
plt.plot(y_pred, label="Predicted Consumption", color="#ff4d4d", linewidth=2)

plt.title("AI Energy Consumption Forecasting System", fontsize=14, fontweight="bold")
plt.xlabel("Time Steps (Hourly Data)", fontsize=12)
plt.ylabel("Energy Consumption", fontsize=12)

plt.legend()
plt.tight_layout()

# -----------------------------
# SAVE IMAGE
# -----------------------------
save_path = "outputs/energy_forecast.png"
plt.savefig(save_path, dpi=300)

print("✅ Graph saved at:", save_path)

# -----------------------------
# SHOW AUTOMATICALLY
# -----------------------------
plt.savefig("outputs/energy_forecast.png")
plt.close()

plt.close()