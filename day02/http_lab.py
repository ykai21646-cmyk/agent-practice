import requests
import time

def test_get():
    r = requests.get(
        "https://httpbin.org/get",
        params={"name": "livia", "age": 5}
    )
    data = r.json()["args"]
    print(data)

def test_post():
    r1 = requests.post(
        "https://httpbin.org/post",
        json={"city": "New York", "days": 3}
    )
    data = r1.json()["json"]
    print(data)

def test_headers():
    r2 = requests.get(
        "https://httpbin.org/headers",
        headers={"X-My-Name": "Kai"}
    )
    data = r2.json()["headers"]
    print(data)

def test_timeout():
    try:
        r3 = requests.get(
                "https://httpbin.org/delay/5",
                timeout=2
            )
        data = r3.status_code
        print(data)
    except requests.Timeout:
        print("Request Timeout!")

def test_status(code):
    wait = 1
    for i in range(4):
        r4 = requests.get(
                f"https://httpbin.org/status/{code}",
                timeout=5
            )
        status = r4.status_code
        if status == 200:
            print("Success!")
            return
        elif status == 401:
            print("认证失败，检查key")
            return
        elif status == 429 or status == 500:
            if i == 3:
                print("重试三次仍然失败")
                return
            else:
                print(f"等{wait}秒后重试")
                time.sleep(wait)
                wait = wait * 2
        else:
            print(f"其他错误：状态码{status}")
            return

# test_get()
# test_post()
# test_headers()
# test_timeout()
test_status(404)