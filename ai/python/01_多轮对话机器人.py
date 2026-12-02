from openai import OpenAI
from openai.types import model

client = OpenAI(
    api_key="sk-pvggceqpbdklddboaekloztozuvqeqgzdvasxlsfhwvomvfb",
    base_url="https://api.siliconflow.cn/v1"
)

# response = client.chat.completions.create(
#     model="Qwen/Qwen3.5-4B",
#     messages=[
#         {"role": "system", "content": "你是一个有用的助手"},
#         {"role": "user", "content": "你好，请介绍一下你自己"}
#     ]
# )
# print(response.choices[0].message.content)

messages = [{"role": "system", "content": "你是一个有用的助手"}]

while True:
    user_text = input("你：")
    if user_text == "退出": break
    messages.append({"role": "user", "content": user_text})
    response = client.chat.completions.create(
        model="Qwen/Qwen3.5-4B",
        messages=messages
    )
    ans = response.choices[0].message.content
    print(ans)
    messages.append({"role": "assistant", "content": ans})
