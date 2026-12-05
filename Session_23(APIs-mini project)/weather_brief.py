"""
Task-3.
<p>Finish with 'weather_brief.py' that reads 'gujarat_forecast.csv' and prints the hottest city-day and the city with
the most total rain. Add fetch_forecast(lat, lon) that uses timeout=10 and try/except requests.exceptions.RequestException
so a failed call prints a message and returns None. Test it once with a valid call for Bhuj and once with an unreachable host,
run the script with `python weather_brief.py`, and submit it.</p>
"""


import csv
import requests

# read the CSV file
with open("gujarat_forecast.csv", "r") as f:
    rows = list(csv.DictReader(f))

hottest = max(rows, key=lambda r: float(r["temp_max_c"]))
print("Hottest:", hottest["city"], hottest["date"], hottest["temp_max_c"])

# total rain for each city
rain = {}
for r in rows:
    rain[r["city"]] = rain.get(r["city"], 0) + float(r["rain_mm"])

wettest = max(rain, key=rain.get)

if rain[wettest] == 0:
    print("Most rain: no rain expected in any city")
else:
    print("Most rain:", wettest, round(rain[wettest], 1), "mm")


def fetch_forecast(lat, lon, url="https://api.open-meteo.com/v1/forecast"):
    params = {"latitude": lat, "longitude": lon,
              "daily": "temperature_2m_max", "timezone": "Asia/Kolkata"}
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        # print only the type of error
        print("Request failed:", type(e).__name__)
        return None


# valid call (Bhuj)
data = fetch_forecast(23.25, 69.67)
if data:
    print("Bhuj max temps:", data["daily"]["temperature_2m_max"])

# unreachable host
print(fetch_forecast(23.25, 69.67, url="https://wrong-host.invalid"))