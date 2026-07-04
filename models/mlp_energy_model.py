# =====================================================
# ENERGY CONSUMPTION – MLP ENERGY WASTE CLASSIFICATION
# =====================================================

import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import Adam


# =====================================================
# 1. LOAD DATA (semicolon separated)
# =====================================================
consumption = pd.read_csv(
    "power-laws-forecasting-energy-consumption-training-data.csv",
    sep=";"
)

weather = pd.read_csv(
    "power-laws-forecasting-energy-consumption-weather.csv",
    sep=";"
)

metadata = pd.read_csv(
    "power-laws-forecasting-energy-consumption-metadata.csv",
    sep=";"
)

holidays = pd.read_csv(
    "power-laws-forecasting-energy-consumption-holidays.csv",
    sep=";",
    engine="python",
    encoding="latin1",
    on_bad_lines="skip"
)


# =====================================================
# 2. BASIC DATA PREPROCESSING
# =====================================================
# Convert date/time columns
consumption["Timestamp"] = pd.to_datetime(consumption["Timestamp"], errors="coerce")
weather["Timestamp"] = pd.to_datetime(weather["Timestamp"], errors="coerce")
holidays["Date"] = pd.to_datetime(holidays["Date"], errors="coerce")

# Remove invalid timestamps
consumption.dropna(subset=["Timestamp"], inplace=True)
weather.dropna(subset=["Timestamp"], inplace=True)


# =====================================================
# 3. DATA INTEGRATION (MERGING)
# =====================================================
data = pd.merge(
    consumption,
    weather,
    on=["SiteId", "Timestamp"],
    how="left"
)

data = pd.merge(
    data,
    metadata,
    on="SiteId",
    how="left"
)


# =====================================================
# 4. HOLIDAY FEATURE
# =====================================================
data["Date"] = data["Timestamp"].dt.date
holidays["Date"] = holidays["Date"].dt.date

data = pd.merge(
    data,
    holidays[["SiteId", "Date"]],
    on=["SiteId", "Date"],
    how="left",
    indicator="HolidayFlag"
)

data["IsHoliday"] = np.where(data["HolidayFlag"] == "both", 1, 0)
data.drop(columns=["HolidayFlag", "Date"], inplace=True)


# =====================================================
# 5. FEATURE ENGINEERING
# =====================================================
data["Hour"] = data["Timestamp"].dt.hour
data["Day"] = data["Timestamp"].dt.day
data["Month"] = data["Timestamp"].dt.month
data["DayOfWeek"] = data["Timestamp"].dt.weekday
data["IsWeekend"] = data["DayOfWeek"].isin([5, 6]).astype(int)

# Lag-based features
data["Prev_Consumption"] = data.groupby("SiteId")["Value"].shift(1)
data["Rolling_Mean_24"] = (
    data.groupby("SiteId")["Value"]
    .rolling(window=24)
    .mean()
    .reset_index(level=0, drop=True)
)

# Remove rows with missing values caused by lagging
data.dropna(inplace=True)


# =====================================================
# 6. ENERGY WASTE LABEL (BINARY CLASSIFICATION)
# =====================================================
data["Expected_Consumption"] = data["Rolling_Mean_24"]

data["Energy_Waste"] = np.where(
    data["Value"] > data["Expected_Consumption"] * 1.20,
    1,
    0
)


# =====================================================
# 7. FEATURE SELECTION
# =====================================================
features = [
    "Temperature",
    "Surface",
    "BaseTemperature",
    "Sampling",
    "IsHoliday",
    "Hour",
    "Day",
    "Month",
    "DayOfWeek",
    "IsWeekend",
    "Prev_Consumption",
    "Rolling_Mean_24"
]

X = data[features]
y = data["Energy_Waste"]


# =====================================================
# 8. TRAIN / TEST SPLIT
# =====================================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# =====================================================
# 9. FEATURE SCALING (IMPORTANT FOR MLP)
# =====================================================
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Save scaler for inference and dashboard
joblib.dump(scaler, "scaler.pkl")


# =====================================================
# 10. BUILD MLP MODEL
# =====================================================
model = Sequential([
    Dense(128, activation="relu", input_shape=(X_train.shape[1],)),
    Dense(64, activation="relu"),
    Dense(32, activation="relu"),
    Dense(1, activation="sigmoid")
])

model.compile(
    optimizer=Adam(learning_rate=0.001),
    loss="binary_crossentropy",
    metrics=["accuracy"]
)


# =====================================================
# 11. TRAIN MODEL
# =====================================================
model.fit(
    X_train,
    y_train,
    epochs=20,
    batch_size=64,
    validation_split=0.2,
    verbose=1
)


# =====================================================
# 12. MODEL EVALUATION
# =====================================================
y_pred = (model.predict(X_test) > 0.5).astype(int)

print("\nClassification Accuracy:")
print(accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


# =====================================================
# 13. SAVE TRAINED MODEL
# =====================================================
model.save("mlp_energy_waste_model.h5")

print("\nMLP Energy Waste Model saved successfully.")
print("Scaler saved successfully as scaler.pkl")
