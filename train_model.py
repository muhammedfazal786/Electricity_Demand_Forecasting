import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
file_path = "data/raw/07.02.26_All India & Regional Demands.xls"

# Read DEMAND sheet
df = pd.read_excel(file_path, sheet_name="DEMAND")

# Keep important columns only
df = df[[
    "TIME",
    "NR_DMD",
    "WR_DMD",
    "SR_DMD",
    "ER_DMD",
    "NER_DMD",
    "All India Demand"
]]

# Rename columns
df.columns = [
    "Time",
    "North_Region",
    "West_Region",
    "South_Region",
    "East_Region",
    "NorthEast_Region",
    "All_India_Demand"
]

# Remove missing rows
df.dropna(inplace=True)

# Convert demand columns to numeric
cols = [
    "North_Region",
    "West_Region",
    "South_Region",
    "East_Region",
    "NorthEast_Region",
    "All_India_Demand"
]

for col in cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove null values again
df.dropna(inplace=True)

# Dataset info
print("\nClean Dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Info:")
print(df.info())

# Save cleaned dataset
df.to_csv("data/processed/cleaned_demand_data.csv", index=False)

print("\nCleaned dataset saved successfully!")

import matplotlib.pyplot as plt
# -----------------------------
# Feature Engineering
# -----------------------------

df["Hour"] = df["Time"].dt.hour
df["Minute"] = df["Time"].dt.minute

# Features
X = df[[
    "Hour",
    "Minute",
    "North_Region",
    "West_Region",
    "South_Region",
    "East_Region",
    "NorthEast_Region"
]]

# Target
y = df["All_India_Demand"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# -----------------------------
# Train Model
# -----------------------------

model = LinearRegression()

model.fit(X_train, y_train)

print("\nModel trained successfully!")

# Predictions
y_pred = model.predict(X_test)

print("\nSample Predictions:\n")

for actual, predicted in zip(y_test[:5], y_pred[:5]):
    print(f"Actual: {actual:.2f} MW | Predicted: {predicted:.2f} MW")


# -----------------------------
# Model Evaluation
# -----------------------------

mae = mean_absolute_error(y_test, y_pred)

r2 = r2_score(y_test, y_pred)

print("\n========== Model Performance ==========")

print(f"\nMean Absolute Error : {mae:.2f}")

print(f"R2 Score            : {r2:.4f}")

# -----------------------------
# Graph 1 : All India Demand
# -----------------------------

plt.figure(figsize=(14,6))

plt.plot(
    df["Time"],
    df["All_India_Demand"],
    color="blue",
    linewidth=2
)

plt.title("All India Electricity Demand")
plt.xlabel("Time")
plt.ylabel("Demand (MW)")

plt.xticks(rotation=45)

plt.grid(True)

plt.savefig("visuals/all_india_demand.png")

plt.show()

plt.close()


# -----------------------------
# Graph 2 : Regional Comparison
# -----------------------------

plt.figure(figsize=(14,6))

plt.plot(df["Time"], df["North_Region"], label="North")
plt.plot(df["Time"], df["West_Region"], label="West")
plt.plot(df["Time"], df["South_Region"], label="South")
plt.plot(df["Time"], df["East_Region"], label="East")
plt.plot(df["Time"], df["NorthEast_Region"], label="NorthEast")

plt.title("Regional Electricity Demand Comparison")

plt.xlabel("Time")
plt.ylabel("Demand (MW)")

plt.legend()

plt.xticks(rotation=45)

plt.grid(True)

plt.savefig("visuals/regional_comparison.png")

plt.show()

plt.close()

# -----------------------------
# Peak Demand Analysis
# -----------------------------

max_demand = df["All_India_Demand"].max()
min_demand = df["All_India_Demand"].min()

peak_time = df.loc[
    df["All_India_Demand"].idxmax(),
    "Time"
]

lowest_time = df.loc[
    df["All_India_Demand"].idxmin(),
    "Time"
]

print("\n========== Demand Analysis ==========")

print(f"\nMaximum Demand : {max_demand:.2f} MW")
print(f"Peak Time      : {peak_time}")

print(f"\nMinimum Demand : {min_demand:.2f} MW")
print(f"Lowest Time    : {lowest_time}")

import joblib

joblib.dump(model, "models/demand_model.pkl")

print("\nModel saved successfully!")

# -----------------------------
# Custom Prediction
# -----------------------------

sample = pd.DataFrame([[
    10,
    30,
    65000,
    80000,
    62000,
    22000,
    2500
]], columns=[
    "Hour",
    "Minute",
    "North_Region",
    "West_Region",
    "South_Region",
    "East_Region",
    "NorthEast_Region"
])

prediction = model.predict(sample)

print("\nPredicted All India Demand:", prediction[0])