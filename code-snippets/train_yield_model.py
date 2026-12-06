"""
Sample script to train a Random Forest Regression model
for crop yield estimation.

IMPORTANT:
- Replace the sample DataFrame with a real labelled dataset.
- Document dataset source, crop type, geographic coverage, year range and units.
- Report MAE, RMSE and R² only after actual evaluation on held-out data.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os

# ---------- 1. Load / Prepare Data ----------
# In a real project, load from CSV / database:
# df = pd.read_csv("data/regional_paddy_yield.csv")

# Synthetic example for demonstration only
np.random.seed(42)
n = 500
df = pd.DataFrame({
    "cultivated_area": np.random.uniform(0.5, 5.0, n),
    "avg_soil_moisture": np.random.uniform(25, 70, n),
    "avg_temperature": np.random.uniform(22, 35, n),
    "avg_humidity": np.random.uniform(40, 85, n),
    "avg_light": np.random.uniform(300, 1200, n),
    "days_since_sowing": np.random.randint(60, 140, n),
})
# Synthetic target (illustrative relationship only)
df["yield_t_ha"] = (
    2.0
    + 0.4 * df["cultivated_area"]
    + 0.03 * df["avg_soil_moisture"]
    - 0.05 * np.abs(df["avg_temperature"] - 28)
    + 0.01 * df["avg_humidity"]
    + 0.0005 * df["avg_light"]
    + 0.01 * df["days_since_sowing"]
    + np.random.normal(0, 0.3, n)
)

FEATURE_COLS = [
    "cultivated_area",
    "avg_soil_moisture",
    "avg_temperature",
    "avg_humidity",
    "avg_light",
    "days_since_sowing",
]
TARGET = "yield_t_ha"

X = df[FEATURE_COLS]
y = df[TARGET]

# ---------- 2. Train / Test Split ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------- 3. Train Model ----------
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=12,
    min_samples_leaf=3,
    random_state=42,
    n_jobs=-1,
)
model.fit(X_train, y_train)

# ---------- 4. Evaluate ----------
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("=== Model Evaluation (held-out test set) ===")
print(f"MAE  : {mae:.3f} t/ha")
print(f"RMSE : {rmse:.3f} t/ha")
print(f"R²   : {r2:.3f}")

# Feature importance
importances = pd.Series(model.feature_importances_, index=FEATURE_COLS)
print("\nFeature Importances:")
print(importances.sort_values(ascending=False))

# ---------- 5. Persist Model ----------
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/random_forest_yield.pkl")
print("\nModel saved to models/random_forest_yield.pkl")

# Remember: never claim accuracy without documenting the real dataset used.
