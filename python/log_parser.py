
import re
import pandas as pd

# Nginx access log location
LOG_FILE = "/var/log/nginx/access.log"

# Regular expression to extract log fields
log_pattern = re.compile(
    r'(?P<client_ip>\S+) \S+ \S+ '
    r'\[(?P<timestamp>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<url>\S+) (?P<protocol>[^"]+)" '
    r'(?P<status>\d{3}) (?P<response_size>\S+)'
)

records = []

# Read Nginx access logs
with open(LOG_FILE, "r") as file:
    for line in file:
        match = log_pattern.search(line)

        if match:
            records.append(match.groupdict())

# Convert records into DataFrame
df = pd.DataFrame(records)

if df.empty:
    raise SystemExit("No valid log records found.")

# Convert data types
df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    format="%d/%b/%Y:%H:%M:%S %z",
    errors="coerce"
)

df["status"] = pd.to_numeric(df["status"], errors="coerce")

df["response_size"] = pd.to_numeric(
    df["response_size"],
    errors="coerce"
)

# Select required columns
df = df[
    ["timestamp", "client_ip", "method",
     "url", "status", "response_size"]
]

# Save CSV
df.to_csv("nginx_logs.csv", index=False)

print("\nProcessed Nginx Logs:")
print(df.head(10))

print("\nTotal records:", len(df))
print("\nCSV file created successfully!")

