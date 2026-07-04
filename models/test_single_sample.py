import numpy as np
import pandas as pd
from tensorflow.keras.models import load_model
from sklearn.preprocessing import StandardScaler
import joblib

#Load trained model
model = load_model("mlp_energy_waste_model.h5")

#Example input (simulate one building at one time)
sample = pd.DataFrame([{
    "Temperature": 32.5,
    "Surface": 1800,
    "BaseTemperature": 18,
    "Sampling": 60,
    "IsHoliday": 0,
    "Hour": 14,
    "Day": 15,
    "Month": 7,
    "DayOfWeek": 2,
    "IsWeekend": 0,
    "Prev_Consumption": 42000,
    "Rolling_Mean_24": 35000
}])

#IMPORTANT: same scaler used in training
scaler = StandardScaler()
sample_scaled = scaler.fit_transform(sample)

prediction = model.predict(sample_scaled)[0][0]

print("Waste Probability:", prediction)

if prediction > 0.5:
    print("Energy Waste Detected !")
else:
    print("Energy Consumption is Normal !")
