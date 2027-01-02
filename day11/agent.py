import requests
import os
from dotenv import load_dotenv
import sys
import json
import time

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

MAX_ROUNDS = 5
TOOLS_SCHEMA = [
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
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a mathematical expression and return the calculation result.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "A mathematical expression, such as '12 * 3 + 5'."
                    }
                },
                "required": ["expression"],
                "additionalProperties": False
            },
            "strict": True
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read the contents of a UTF-8 text file inside the data directory.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "File path inside the data directory, such as 'data/notes.txt'."
                    }
                },
                "required": ["path"],
                "additionalProperties": False
            },
            "strict": True
        }
    },
]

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

def calculator(expression):
    allowed = "0123456789+-*/(). "
    for ch in expression:
        if ch not in allowed:
            return f"不在允许的范围内: {ch}"
    try:
        result = eval(expression)
        return str(result)
    
    except Exception as e:
        return f"计算出错：{e}"

def read_file(path):
    base = os.path.abspath("data")
    full = os.path.abspath(path)
    if not full.startswith(base + os.sep):
        return "拒绝访问：只能读取 data 文件夹里的文件"
    else:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()

        except Exception as e:
            return f"读取出错：{e}"

TOOLS = {
            "get_weather": get_weather,
            "calculator": calculator,
            "read_file": read_file,
        }

def call_models(messages):
    r = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "gpt-6-luna",
            "messages": messages,
            "tools": TOOLS_SCHEMA,
            "reasoning_effort" : "none",
        },
        timeout = 30,
    )
    if r.status_code == 401:
        return {
            "role": "assistant",
            "content": "key无效"
        }
    elif r.status_code != 200:
        return {
            "role": "assistant",
            "content": f"status_code is {r.status_code}" + ", " + r.text
        }
    response = r.json()["choices"][0]["message"]
    
    return response

def run_agent(question, messages):
    tools_used = []

    messages.append({"role": "user", "content": question})

    for i in range(MAX_ROUNDS):
        response = call_models(messages)
        messages.append(response)

        if not response.get("tool_calls"):
            return response["content"], True, tools_used

        for call in response["tool_calls"]:
            function = call["function"]
            name = function["name"]
            tools_used.append(name)
            arguments = function["arguments"]

            print(f"[调用工具] {name} {arguments}")

            start = time.perf_counter()
            try:
                args = json.loads(arguments)
            except json.JSONDecodeError as e:
                args = arguments
                result = f"JSON参数解析失败：{e}"

            else:
                if name in TOOLS:
                    try:
                        result = TOOLS[name](**args)
                    except Exception as e:
                        result = f"工具 {name} 执行出错：{e}"            
                else:
                    result = f"没有 {name} 这个工具，现在能用的工具有{list(TOOLS.keys())}"
                
            duration = time.perf_counter() - start

            line = {"round": i + 1, "tool": name, "args": args, "result": result, "duration": duration}

            text = json.dumps(line, ensure_ascii=False)
            with open("trace.jsonl", "a", encoding="utf-8") as f:
                f.write(text + "\n")

            messages.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "content": result
            })

    else:
        return "问题太复杂了，可以把问题拆小一点再问", True, tools_used

# with open("questions.txt", "r", encoding="utf-8") as f:
#     total = 0
#     success = 0
#     for line in f:
#         question = line.strip()
#         if not question:
#             continue
#         else:
#             print(question)
#             answer, ok = run_agent(question)
#             total += 1
#             if ok:
#                 success += 1
#             print(answer)
#             print(ok)
#     print(f"成功 {success} / {total}")