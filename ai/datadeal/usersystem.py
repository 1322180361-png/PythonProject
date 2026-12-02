from db import *


class UserSystem:
    @staticmethod
    def register(username, password):
        with DB(password='Root@123456') as db:
            if db.query("select id from users where username = %s", (username,)):
                print("注册失败，用户已存在")
            else:
                db.execute("insert into users(username,password)values (%s,%s)", (username, password))
                print("注册成功")

    @staticmethod
    def login(username, password):
        with DB(password='Root@123456') as db:
            user = db.query("select id from users where username = %s and password = %s", (username, password))
            if user:
                print("登录成功")
            else:
                print("登录失败")


# UserSystem.register(
#     username="minchin",
#     password="999191"
# )

UserSystem.login("minchin","999191")
