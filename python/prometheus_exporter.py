
import time
import pandas as pd

from prometheus_client import Gauge, start_http_server

# Phase 3 output CSV
CSV_FILE = "anomaly_results.csv"

# Prometheus metrics

requests_per_minute = Gauge(
    "nginx_requests_per_minute",
    "Total number of requests per minute"
)

errors_per_minute = Gauge(
    "nginx_errors_per_minute",
    "Total number of error requests per minute"
)

http_4xx_per_minute = Gauge(
    "nginx_http_4xx_per_minute",
    "Number of HTTP 4xx errors per minute"
)

http_5xx_per_minute = Gauge(
    "nginx_http_5xx_per_minute",
    "Number of HTTP 5xx errors per minute"
)

unique_ips = Gauge(
    "nginx_unique_ips",
    "Number of unique client IPs per minute"
)

avg_response_size = Gauge(
    "nginx_avg_response_size_bytes",
    "Average response size in bytes"
)

error_rate = Gauge(
    "nginx_error_rate",
    "Percentage of error requests (0 to 100)"
)

anomaly_detected = Gauge(
    "ml_anomaly_detected",
    "1 if anomaly detected, otherwise 0"
)

anomaly_score = Gauge(
    "ml_anomaly_score",
    "Isolation Forest anomaly score"
)


def update_metrics():

    try:
        df = pd.read_csv(CSV_FILE)

        if df.empty:
            print("CSV file is empty")
            return

        # Select latest record
        latest = df.iloc[-1]

        # Traffic metrics
        requests_per_minute.set(
            float(latest["request_count"])
        )

        errors_per_minute.set(
            float(latest["error_count"])
        )

        http_4xx_per_minute.set(
            float(latest["status_4xx_count"])
        )

        http_5xx_per_minute.set(
            float(latest["status_5xx_count"])
        )

        unique_ips.set(
            float(latest["unique_ips"])
        )

        avg_response_size.set(
            float(latest["avg_response_size"])
        )

        error_rate.set(
            float(latest["error_rate"]) * 100
        )

        # ML anomaly detection
        prediction = int(latest["prediction"])

        anomaly_detected.set(
            1 if prediction == -1 else 0
        )

        anomaly_score.set(
            float(latest["anomaly_score"])
        )

        print(
            "Metrics updated successfully | "
            f"Requests: {latest['request_count']} | "
            f"Errors: {latest['error_count']} | "
            f"Status: {latest['anomaly_status']}"
        )

    except Exception as e:
        print("Error updating metrics:", e)


if __name__ == "__main__":

    # Start Prometheus exporter
    start_http_server(8000, addr="127.0.0.1")

    print("Prometheus exporter running on port 8000")

    while True:
        update_metrics()
        time.sleep(15)

