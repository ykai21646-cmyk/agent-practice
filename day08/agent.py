import requests
import os
from dotenv import load_dotenv
import sys
import json

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

def get_weather(city):
    r = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1, "language": "zh"},
        timeout=30
    )

    data = r.json()

    if "results" not in data:
        return("The city doesn't exist.")

    lat = data["results"][0]["latitude"]
    lon = data["results"][0]["longitude"]

    r1 = requests.get(
        "https://api.open-meteo.com/v1/forecast", 
        params={"latitude": lat, "longitude": lon, 
                "daily": "temperature_2m_max,temperature_2m_min", 
                "timezone": "auto", "forecast_days": 4},
        timeout=30
    )

    data1 = r1.json()

    text = ""

    for i in range(1, 4):
        day = data1["daily"]["time"][i]
        tmax = data1["daily"]["temperature_2m_max"][i]
        tmin = data1["daily"]["temperature_2m_min"][i]
        text += f"{city}: {day} the highest temperature is {tmax}, the lowest temperature is {tmin} \n"
        
    return text

messages = []

question = input("你：")
messages.append({"role": "user", "content": question})

def call_models(messages):
    r = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "gpt-6-luna",
            "messages": messages,
            "tools": [
                {
                    "type": "function",
                    "function": {
                        "name": "get_weather",
                        "description": "Get weather forecasts for the next three days.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "city": {
                                    "type": "string",
                                    "description": "City name"
                                }
                            },
                            "required": ["city"],
                            "additionalProperties": False
                        },
                        "strict": True
                    }
                }
            ],
            "reasoning_effort" : "none",
        },
        timeout = 30,
    )
    if r.status_code == 401:
        print("key无效")
        sys.exit()
    elif r.status_code != 200:
        print(f"status_code is {r.status_code}" + ", " + r.text)
        sys.exit()
    response = r.json()["choices"][0]["message"]
    
    return response

for i in range(5):
    response = call_models(messages)
    messages.append(response)

    if not response.get("tool_calls"):
        print(response["content"])
        break

    for call in response["tool_calls"]:
        function = call["function"]
        name = function["name"]
        arguments = function["arguments"]
        args = json.loads(arguments)
        print(f"[调用工具] {name} {args}")

        if name == "get_weather":
            result = get_weather(**args)

        messages.append({
            "role": "tool",
            "tool_call_id": call["id"],
            "content": result
        })

else:
    print("超出最大轮数")