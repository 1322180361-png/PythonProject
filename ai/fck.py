# import json
#
# # python字典->JSON字符串
# data = {"model": "gpt4.0", "age": 24}
# json_str = json.dumps(data, ensure_ascii=False, indent=2)
# print(json_str)
# # JSON字符串->python字典
# loaded_data = json.loads(json_str)
# print(loaded_data)
# # 写json文件
# with open("data.json", "w", encoding="utf-8") as f:
#     json.dump(loaded_data, f, ensure_ascii=False, indent=2)
#
# # 读json文件
# with open('data.json', 'r', encoding="utf-8") as f:
#     data = json.load(f)
#     print(data)
#
# # 时间处理操作
# from datetime import datetime, timedelta
# now = datetime.now()
# print(now.strftime("%Y-%m-%d %H:%M:%S"))
# # 字符串解析为时间
# dt = datetime.strptime("2025-03-14","%Y-%m-%d")
# # 时间加减
# tomorrow = now + timedelta(days=1)
#
# # request请求
import requests
# def fetch_weather(city):
#     url = f"https://wttr.in/{city}?format=j1"
#     response = requests.get(url,timeout=5)
#     if response.status_code == 200:
#         return response.json()
#     else:
#         return f"请求失败"
#
# print(fetch_weather("Chengdu"))

# def fetch_data(url):
#     try:
#         response = requests.get(url,timeout=5)
#         response.raise_for_status() # 如果状态码是4XX或者5XX，主动抛出异常
#         return response.json()
#     except requests.exceptions.Timeout:
#         print(f"请求超时")
#     except requests.exceptions.ConnectionError:
#         print(f"网络连接失败")
#     except requests.exceptions.HTTPError as err:
#         print(f"服务器响应异常：{err}")
#     except Exception as err:
#         print(f"发生未知错误：{err}")
#     return None
#
# data = fetch_data("https://httpbin.org/delay/6")

def search_temp(temp):
    if not 0.0 <= temp <= 2.0:
        raise ValueError(f"输入参数错误{temp},必须在0.0到2.0之间")
    print(f"温度已经设置为{temp}")

search_temp(3)