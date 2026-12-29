import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

messages = []

while True:
    text = input("你：")
    if text == "exit":
        break
    messages.append({"role": "user", "content": text})

    r = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "gpt-6-luna",
            "messages": messages
        },
        timeout = 30,
    )
    if r.status_code == 401:
        print("key无效")
        break
    elif r.status_code != 200:
        print(f"status_code is {r.status_code}" + ", " + r.text)
        messages.pop()
        continue
    response = r.json()["choices"][0]["message"]["content"]
    messages.append({"role": "assistant", "content": response})
    print("AI: " + response)
    usage = r.json()["usage"]
    print(f"本轮token: "
          f"发送{usage['prompt_tokens']}, "
          f"回复{usage['completion_tokens']}, "
          f"合计{usage['total_tokens']}"
    )