import os
import requests
from dotenv import load_dotenv
import sys
import json

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

def validate(content):
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        return "不是合法JSON"
    if not isinstance(data, dict):
        return "data不是字典"
    if "items" not in data:
        return "缺少items字段"
    if not isinstance(data["items"], list):
        return "items不是列表"

    for i, expense in enumerate(data["items"], start=1):
        if not isinstance(expense, dict):
            return f"第{i}项不是字典"
        if "item" not in expense:
            return f"第{i}项缺少item字段"
        if "amount" not in expense:
            return f"第{i}项缺少amount字段"
        if "category" not in expense:
            return f"第{i}项缺少category字段"
        if expense["category"] not in ["餐饮", "交通", "学习", "其他"]:
            return f"第{i}项 category 必须是 餐饮、交通、学习、其他 之一"
        if not isinstance(expense["amount"], (int, float)):
            return f"第{i}项amount不是数字"

    return None

messages = [
    {
        "role": "system",
        "content": """
    你是一个记账助手，需要把用户说的话转换成 JSON 列表。
    每一项包含 item、amount、category 三个字段。
    返回格式示例：
    {
        "items": [
            {
                "item": "...",
                "amount": 数字, 
                "category": "..."
            }
        ]
    }
    amount 必须是数字。
    category 只能是 餐饮、交通、学习、其他 之一。
"""
    },
    {
        "role": "user",
        "content": "今天午饭 35，打车 20，买书 89, 看电影 50"
    }
]

error = None

for i in range(3):
    r = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "gpt-6-luna",
            "messages": messages,
            "response_format": {"type": "json_object"}
        },
        timeout = 30,
    )
    if r.status_code == 401:
        print("key无效")
        sys.exit()
    elif r.status_code != 200:
        print(f"status_code is {r.status_code}" + ", " + r.text)
        continue
    response = r.json()["choices"][0]["message"]["content"]
    error = validate(response)
    if error is not None:
        if i < 2:
            print(f"格式有误{error}, 正在重试")
        messages.append({"role": "assistant", "content": response})
        messages.append({"role": "user", "content": f"你的输出有问题：{error}。请按要求重新生成。"})
        continue
    print(f"AI: {r.status_code}" + response)
    data = json.loads(response)["items"]
    print(data)
    if os.path.exists("expenses.json"):
        with open("expenses.json", "r", encoding="utf-8") as f:
            old = json.load(f)
    else:
        old = []

    old.extend(data)
        
    with open("expenses.json", "w", encoding="utf-8") as f:
        json.dump(old, f, ensure_ascii=False, indent=4)
    totals = {}

    for expense in old:
        category = expense["category"]
        amount = expense["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    for category, amount in totals.items():
        print(f"{category}: {amount}元")

    break

else:
    print("重试两次后依然失败")