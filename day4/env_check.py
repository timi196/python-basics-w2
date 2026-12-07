import sys
import requests
import pandas as pd

print("Python 路径:", sys.executable)
print("pandas 版本:", pd.__version__)

try:
    r = requests.get("https://httpbin.org/get", timeout=10)
    print("状态码:", r.status_code)
    print("返回的键:", list(r.json().keys()))
except requests.RequestException as e:
    print("请求失败:", e)

df = pd.read_csv("data.csv")
print(df)
print("平均分:", df["score"].mean())