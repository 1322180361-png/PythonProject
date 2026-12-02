import pymysql

"""
1、先执行 对象 = 类() 实例化
2、自动调用 obj.__enter__()
3、__enter__ 的返回值，赋值给 as 后面的变量
4、执行 with 内部的代码
5、不管里面有没有报错，最后一定会调用 obj.__exit__(exc_type, exc_val, exc_tb)
"""
class DB:
    def __init__(self, host='localhost', user='root', password='', db='ai_chat_app'):
        self.config = {'host': host, 'user': user, 'password': password, 'database': db}

    def __enter__(self):
        # 进入with语句块时，自动建立连接和游标
        self.conn = pymysql.connect(**self.config)
        self.cursor = self.conn.cursor()
        # 返回工具类，供外部使用
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:  # 没有异常就退出
            self.conn.commit()
        else:
            self.conn.rollback()  # 有异常就回滚
        self.cursor.close()
        self.conn.close()

    def query(self, sql, params=None):
        """查询操作，返回所有结果"""
        self.cursor.execute(sql, params or ())
        return self.cursor.fetchall()

    def execute(self, sql, params=None):
        """增删改操作，返回受影响行数"""
        return self.cursor.execute(sql, params or ())

if __name__ == "__main__":
    with DB(password='Root@123456') as db:
        users = db.query("select id,username from users where id > %s",(1,))
        print(users)