import pymysql

# 连接数据库
conn = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="Root@123456",
    charset="utf8mb4"
)
# 创建游标，可以理解为执行SQL的一个操作杆
cursor = conn.cursor()
# # 查看mysql版本
# cursor.execute("SELECT VERSION()")
# # 获取结果
# res = cursor.fetchone()
# print("MySQL版本：", res[0])
#
# # 新建一个测试库（可选）
# cursor.execute("CREATE DATABASE IF NOT EXISTS test_python DEFAULT CHARACTER SET utf8mb4;")
# print("数据库 test_python 创建成功")

cursor.execute("use ai_chat_app")
# cursor.execute("select id,username from users")
# all_users = cursor.fetchall()
# print(all_users)
#
# # 查询单个用户
# cursor.execute("select * from users where username=%s",('aiden',))
# user = cursor.fetchone()
# print(user)

# # 插入数据
# cursor.execute("insert into users (username,password) values (%s,%s)", ('oscar', '123456'))
# conn.commit() # 数据修改操作，必须手动提交
# print(f"插入了{cursor.rowcount}行数据")

# 更新与修改
cursor.execute("update users set username = %s where id = %s",('Alice',1))
conn.commit()
cursor.execute("delete from users where id = %s",(3,))
conn.commit()
# 先关游标，再关连接
cursor.close()
conn.close()
