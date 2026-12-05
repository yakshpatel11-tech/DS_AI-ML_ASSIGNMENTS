"""
Task-3.
Write 'aqi_hourly_job.py' with run_once() that fetches the 10 cities and appends one row per
city (timestamp, city, pm2_5 for the current hour) to 'aqi_history.csv', writing the header only once.
Add a loop using INTERVAL_SECONDS = 3600, but test with INTERVAL_SECONDS = 20 and ROUNDS = 3. 
After the test run the file must hold 30 data rows. Hint: Use datetime.now().hour as the index into the 24 hourly values.

Task-4.
Finish by adding fetch_city(lat, lon, retries=3) to 'aqi_hourly_job.py' using timeout=10, waiting 2 ** attempt seconds
before a retry on HTTP 429 or a RequestException, and writing each failure with a timestamp to 'aqi_errors.log'.
Test once with hourly='not_a_variable' (the API replies 400) and once with an unreachable host; 
the log must have at least 2 lines. Submit the script and log.
"""

import requests
import csv
import os
import time
from datetime import datetime

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
INTERVAL_SECONDS = 20  # real job: 3600
ROUNDS = 3

CITIES = {
    "Ahmedabad": (23.03, 72.58), "Surat": (21.17, 72.83),
    "Vadodara": (22.31, 73.18), "Rajkot": (22.30, 70.80),
    "Mumbai": (19.08, 72.88), "Delhi": (28.61, 77.21),
    "Pune": (18.52, 73.86), "Bengaluru": (12.97, 77.59),
    "Chennai": (13.08, 80.27), "Kolkata": (22.57, 88.36)
}


def log_error(message):
    with open("aqi_errors.log", "a") as f:
        f.write(f"{datetime.now()} {message}\n")


def fetch_city(lat, lon, retries=3, hourly="pm2_5", url=URL):
    params = {"latitude": lat, "longitude": lon, "hourly": hourly,
              "forecast_days": 1, "timezone": "Asia/Kolkata"}

    for attempt in range(retries):
        try:
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                return response.json()["hourly"][hourly]
            log_error(f"HTTP {response.status_code}")
            if response.status_code != 429:  # only 429 is retried
                return None
        except requests.exceptions.RequestException as e:
            log_error(type(e).__name__)

        if attempt < retries - 1:
            time.sleep(2 ** attempt)  # wait 1s, then 2s

    return None


def run_once():
    new_file = not os.path.exists("aqi_history.csv")

    with open("aqi_history.csv", "a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["timestamp", "city", "pm2_5"])

        for city, (lat, lon) in CITIES.items():
            values = fetch_city(lat, lon)
            now = datetime.now()
            pm = values[now.hour] if values else None
            writer.writerow([now, city, pm])


for i in range(ROUNDS):
    run_once()
    print("Round", i + 1, "done")
    if i < ROUNDS - 1:
        time.sleep(INTERVAL_SECONDS)

# error tests
fetch_city(23.03, 72.58, hourly="not_a_variable")
fetch_city(23.03, 72.58, url="https://wrong-host.invalid")
print("Error tests done")