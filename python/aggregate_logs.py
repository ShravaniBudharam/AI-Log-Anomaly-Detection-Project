
import pandas as pd

# Step 1: Read Phase 2 CSV
df = pd.read_csv("nginx_logs.csv")

# Step 2: Convert timestamp
df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    utc=True,
    errors="coerce"
)

# Step 3: Convert numeric columns
df["status"] = pd.to_numeric(
    df["status"], errors="coerce"
)

df["response_size"] = pd.to_numeric(
    df["response_size"], errors="coerce"
)

# Step 4: Remove invalid records
df = df.dropna(subset=["timestamp", "status"])

if df.empty:
    raise SystemExit("No valid records available.")

# Step 5: Set timestamp as index
df = df.set_index("timestamp").sort_index()

# Step 6: Aggregate requests into one-minute intervals
features = df.resample("1min").agg(
    request_count=("status", "count"),
                                                                                                                                                                                                                               
    error_count=(
        "status",
        lambda x: (x >= 400).sum()
    ),

    status_4xx_count=(
        "status",
        lambda x: x.between(400, 499).sum()
    ),

    status_5xx_count=(
        "status",
        lambda x: x.between(500, 599).sum()
    ),

    unique_ips=("client_ip", "nunique"),

    avg_response_size=("response_size", "mean")
)

# Step 7: Handle empty intervals
count_columns = [
    "request_count",
    "error_count",
    "status_4xx_count",
    "status_5xx_count",
    "unique_ips"
]

features[count_columns] = features[count_columns].fillna(0)

features["avg_response_size"] = (
    features["avg_response_size"].fillna(0)
)

# Step 8: Calculate error rate
features["error_rate"] = (
    features["error_count"] /
    features["request_count"].replace(0, 1)
)

# Step 9: Save aggregated dataset
features.to_csv("minute_features.csv")

# Step 10: Display results
print("\nOne-Minute Aggregated Features:")
print(features)

print("\nTotal minute intervals:", len(features))

print("\nFile saved: minute_features.csv")

