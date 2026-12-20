import requests
import sys

city = sys.argv[1]

r = requests.get(
    "https://geocoding-api.open-meteo.com/v1/search",
    params={"name": city, "count": 1, "language": "zh"},
)

data = r.json()

if "results" not in data:
    print("The city doesn't exist.")
    sys.exit()

lat = data["results"][0]["latitude"]
lon = data["results"][0]["longitude"]

"""https://api.open-meteo.com/v1/forecast
    ?latitude=30.29365&longitude=120.16142
    &daily=temperature_2m_max,temperature_2m_min
    &timezone=auto&forecast_days=4"""

r1 = requests.get(
    "https://api.open-meteo.com/v1/forecast", 
    params={"latitude": lat, "longitude": lon, 
            "daily": "temperature_2m_max,temperature_2m_min", 
            "timezone": "auto", "forecast_days": 4}
)

data1 = r1.json()

for i in range(1, 4):
    day = data1["daily"]["time"][i]
    tmax = data1["daily"]["temperature_2m_max"][i]
    tmin = data1["daily"]["temperature_2m_min"][i]
    print(f"{day} the highest temperature is {tmax}, the lowest temperature is {tmin}")