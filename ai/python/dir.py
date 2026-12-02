# age = int(input("Enter your age: "))
# if age >= 18:
#     print("已成年，请进入")
# elif age >= 12:
#     print("青少年，需要家长陪同")
# else:
#     print("儿童禁止进入")
# total = 0
# while total < 10:
#     weight = float(input("Weight: "))
#     total = total + weight
from os import name
from os.path import join

# fruits = ['apple', 'banana', 'orange']
# for index, fruit in enumerate(fruits):
#     print(index, fruit)
#
# for num in range(10):
#     print(num)
#
# for i in range(1,10):
#     for j in range(1,i + 1):
#         print(f"{i}x{j}={i * j}",end= "\t")
#     print()
# def user_imf(name, age=18, *habitats, **extras):
#     print(f"姓名：{name}，年龄：{age}")
#     if habitats:
#         print(f"爱好：{','.join(habitats)}")
#     if extras:
#         print(f"附加信息：{extras}")
#
#
# user_imf("shenhui",30,"run","game",city="beijing",job="code")
#
# def build_payload(model,*messages,**options):
#     payload = {"model":model,"messages":list(messages)}
#     payload.update(options)
#     return payload
#
# s = build_payload("GPT4.0",{"role":"user"}, {"content":"nihao"},tem = 10)
# print(s)