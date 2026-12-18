# AI-Powered Log Anomaly Detection

## Project Overview

AI-Powered Log Anomaly Detection is a monitoring system designed to analyze Nginx web server logs, identify unusual traffic patterns and detect potential anomalies using Machine Learning.

The project processes server access logs, extracts meaningful metrics, and uses an Isolation Forest algorithm to identify abnormal behavior. Prometheus collects application metrics, while Grafana provides visual dashboards for monitoring traffic and HTTP errors.

## Objectives

- Monitor Nginx web server activity.
- Extract useful information from access logs.
- Aggregate requests into one-minute intervals.
- Calculate traffic and HTTP error metrics.
- Detect unusual traffic patterns using Isolation Forest.
- Export monitoring metrics to Prometheus.
- Visualize traffic, errors and monitoring metrics in Grafana.

## Technologies Used

| Technology | Purpose |
|---|---|
| AWS EC2 | Cloud hosting environment |
| Ubuntu | Operating system |
| Nginx | Web server |
| Python | Log processing and ML |
| Pandas | Data processing |
| Scikit-learn | Isolation Forest |
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| Git & GitHub | Version control |

## System Architecture

```text
             User Requests
                   |
                   v
             Nginx Web Server
                   |
                   v
             Nginx Access Logs
                   |
                   v
          Python Log Processing
                   |
                   v
          Structured Log Data
                   |
                   v
        One-Minute Aggregation
                   |
                   v
          Feature Generation
                   |
                   v
          Isolation Forest ML
                   |
                   v
          Anomaly Detection
                   |
                   v
           Results / CSV
                   |
                   v
          Prometheus Exporter
                   |
                   v
              Prometheus
                   |
                   v
               Grafana
                   |
                   v
          Monitoring Dashboard
```

*Note: Update this architecture if your actual implementation uses a different data flow or if some components are not yet integrated.*

## Project Implementation

### Phase 1 — Nginx Setup
- Launched an Ubuntu EC2 instance.
- Installed and configured Nginx.
- Hosted a sample HTML webpage.
- Generated normal and error HTTP requests.
- Verified Nginx access logs.

### Phase 2 — Log Processing
- Read Nginx access logs using Python.
- Extracted timestamps, HTTP status codes, client IP addresses and response sizes.
- Converted raw log entries into structured CSV data.

### Phase 3 — Machine Learning Anomaly Detection
- Aggregated requests into one-minute intervals.
- Calculated traffic and error metrics.
- Applied the Isolation Forest algorithm.
- Generated anomaly detection results.

### Phase 4 — Monitoring Integration
- Integrated application metrics with Prometheus.
- Configured Prometheus to scrape the Python exporter.
- Exposed request and HTTP error metrics.

### Phase 5 — Grafana Visualization
- Connected Grafana with Prometheus.
- Created monitoring dashboards.
- Visualized request traffic.
- Compared HTTP 4xx and 5xx errors.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AILogAnomalyDetection.git

cd AILogAnomalyDetection
```

### 2. Create a Python virtual environment

```bash
python3 -m venv venv

source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r python/requirements.txt
```

### 4. Configure Nginx

Install Nginx and configure it to generate access logs.

### 5. Run log processing

```bash
python python/aggregate_logs.py
```

### 6. Run the ML model

```bash
python python/train_model.py
```

### 7. Start the Prometheus exporter

```bash
python python/prometheus_exporter.py
```

### 8. Configure Prometheus and Grafana

- Configure Prometheus using the provided configuration.
- Add Prometheus as a Grafana data source.
- Import the dashboard JSON from the dashboards directory.

*Adjust script names and commands to match the final files in your repository.*

## Test Scenarios

| Test scenario | Expected result |
|---|---|
| Normal HTTP requests | Successful requests recorded |
| Invalid URL requests | HTTP 404 errors recorded |
| Server error requests | HTTP 5xx errors recorded when generated |
| High request traffic | Increased request metrics |
| Abnormal traffic pattern | Potential anomaly flagged by ML |
| Prometheus scraping | Metrics successfully collected |
| Grafana visualization | Metrics displayed in dashboards |

## Project Results

<img width="1917" height="972" alt="image" src="https://github.com/user-attachments/assets/f94056ca-3af3-45cf-96ad-e8445b600261" />

<img width="1917" height="972" alt="image" src="https://github.com/user-attachments/assets/559bc8f2-3174-445f-9ea5-a50d27b6dd58" />


<img width="1917" height="968" alt="image" src="https://github.com/user-attachments/assets/eda90ee4-f3a7-418d-a99c-8545ca09b2ee" />


## Future Improvements

- Real-time anomaly alerts.
- Email or notification integration.
- Advanced anomaly detection algorithms.
- Improved traffic pattern analysis.
- Automated model retraining.



---

This project was developed as a hands-on implementation of cloud infrastructure, Python-based log analytics, machine learning and monitoring technologies.
