# class AIModelClient:
#     company = "AI COMPANY"
#     def __init__(self, model_name,api_key):
#         self.model_name = model_name
#         self.api_key = api_key
#
#     def call(self,prompt):
#         """大模型调用"""
#         print(f"模型 {self.model_name} 被调用，提示词：{prompt}")
#
# # 创建对象
# client = AIModelClient("GPT-2","asuiadhuhandsan")
#
# print(client.company)
# print(client.model_name)
#
# client.call("你好")
#
# class User:
#     def __init__(self,username,password):
#         self.username = username
#         self.__password = password # 私有属性 外部无法访问
#
# new_user = User("aiden","12314")
# print(new_user.username)
# # print(new_user.__password) # 无法访问
# print(new_user._User__password) # 可以访问

# class Student:
#     def __init__(self, name,score):
#         self.name = name
#         self.__score = 0
#     @property
#     def score(self):
#         """像访问属性一样获取分数"""
#         return self.__score
#     @score.setter
#     def score(self,score):
#         """修改分数"""
#         self.__score = score
#
# stu = Student("aiden",10)
# print(stu.score)# 0
# stu.score = 20
# print(stu.score) # 20
#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def instruction(self):
#         print(f"我是{self.name},年龄{self.age}")
#
#
# class Student(Person):
#     def __init__(self, name, age, subject):
#         super().__init__(name, age)
#         self.subject = subject
#
#     # 重新instruction方法
#     def instruction(self):
#         print(f"我是{self.name},教{self.subject}")
#
# person = Person("Li",21)
# person.instruction()
# stu = Student("adi",10,["数学","英语"])
# stu.instruction()

# class Cat:
#     def speek(self):
#         return "喵喵喵"
#
# class Dog:
#     def speek(self):
#         return "汪汪汪"
#
# def animal_speek(animal):
#     print(animal.speek())
#
# animal_speek(Cat())
# animal_speek(Dog())
# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def __add__(self, other):
#         return Vector(self.x + other.x, self.y + other.y)
#
#     def __str__(self):
#         return f"({self.x}, {self.y})"
#
# v1 = Vector(1, 2)
# v2 = Vector(2, 3)
# print(v1 + v2)

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "已借出" if self.is_borrowed else "可借阅"
        return f"{self.title} by {self.author} - {status}"


class Student:
    school = "AI 学院"

    def __init__(self, name):
        self.name = name
        self.__borrowed_books = []  # 私有属性

    def borrow_book(self, book):
        if not book.is_borrowed:
            book.is_borrowed = True
            self.__borrowed_books.append(book)
            print(f"{self.name}成功借阅：{book.title}")
        else:
            print(f"{book.title}已经被借走")

    def show_books(self):
        for book in self.__borrowed_books:
            print(f"-{book.title}")


book1 = Book("Python", "asd")
book2 = Book("java", "java")
stu = Student("小明")
stu.borrow_book(book1)
stu.borrow_book(book2)
stu.borrow_book(book2)
stu.show_books()
print(book1)

if __name__ == "__main__": # 只有直接执行此py文件时才会执行此代码。当导入此py时，不会执行
    print(stu)