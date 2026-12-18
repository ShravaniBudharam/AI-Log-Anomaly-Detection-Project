
import pandas as pd
import numpy as np

from sklearn.ensemble import IsolationForest
import joblib

# Step 1: Read aggregated dataset
df = pd.read_csv("minute_features.csv")

# Step 2: Define ML features
feature_columns = [
    "request_count",
    "error_count",
    "status_4xx_count",
    "status_5xx_count",
    "unique_ips",
    "avg_response_size",
    "error_rate"
]

# Step 3: Prepare input data
X = df[feature_columns].copy()

X = X.replace([np.inf, -np.inf], np.nan)
X = X.fillna(0)

# Step 4: Check dataset size
if len(X) < 10:
    raise SystemExit(
        "Not enough minute intervals. "
        "Collect more traffic before training."
    )

# Step 5: Create Isolation Forest model
model = IsolationForest(
    n_estimators=200,
    contamination="auto",
    random_state=42
)

# Step 6: Train the model
model.fit(X)

print("\nIsolation Forest model trained successfully!")

# Step 7: Predict anomalies
predictions = model.predict(X)

# Step 8: Calculate anomaly scores
scores = -model.decision_function(X)

# Step 9: Add results to dataset
df["anomaly_score"] = scores

df["prediction"] = predictions

df["anomaly_status"] = df["prediction"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Step 10: Save anomaly results
df.to_csv("anomaly_results.csv", index=False)

# Step 11: Save trained model
joblib.dump(model, "isolation_forest_model.joblib")

# Step 12: Display results
print("\nAnomaly Detection Results:")

print(
    df[
        [
            "request_count",
            "error_count",
            "error_rate",
            "anomaly_score",
            "anomaly_status"
        ]
    ]
)

print("\nDetection Summary:")
print(df["anomaly_status"].value_counts())

print("\nAnomaly results saved to anomaly_results.csv")
print("Trained model saved to isolation_forest_model.joblib")

