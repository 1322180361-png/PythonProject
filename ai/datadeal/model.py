from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from orm import Base, engine, SessionLocal


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), nullable=False, unique=True)
    password = Column(String(255), nullable=False)
    create_time = Column(DateTime, default=datetime.now)

    # 关联Conversation（类名字符串，大写）
    conversations = relationship("Conversation", back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, username={self.username})>"


class Conversation(Base):
    __tablename__ = 'conversations'
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    role = Column(Enum("user", "assistant"), nullable=False)
    content = Column(Text, nullable=False)
    create_time = Column(DateTime, default=datetime.now)

    user = relationship("User", back_populates="conversations")

    def __repr__(self):
        return f"<Conversation(id={self.id}, role={self.role})>"


# # 创建所有表，只执行一次！重复执行不会报错（存在则跳过）
# Base.metadata.create_all(engine)


def create_user(username: str, password: str):
    db = SessionLocal()
    try:
        if db.query(User).filter(User.username == username).first():
            return False, "用户名已存在"
        user = User(username=username, password=password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return True, f"注册成功，用户ID:{user.id}"
    finally:
        db.close()


# success, msg = create_user(username="admin", password="")


def get_all_users():
    db = SessionLocal()
    try:
        users = db.query(User).all()
        for user in users:
            print(f"{user.id}: {user.username},创建于{user.create_time}")
        return users
    finally:
        db.close()


def get_user_by_name(username: str):
    db = SessionLocal()
    try:
        return db.query(User).filter(User.username == username).first()
    finally:
        db.close()


# 获取某个用户的所有对话
def get_conversation_by_user(user_id: int):
    db = SessionLocal()
    try:
        conversations = (db.query(Conversation).filter(Conversation.user_id == user_id)
                         .order_by(Conversation.create_time.asc())
                         .all())
        for c in conversations:
            print(f"[{c.role}][{c.content}]")
        return conversations
    finally:
        db.close()


# 更改数据
def modify_username(user_id: int, new_username: str):
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return False, "用户不存在"
        user.username = new_username
        db.commit()
        return True, "更新成功"
    finally:
        db.close()


# modify_username(user_id=1, new_username="alice")

# 删除数据
def delete_user(user_id: int):
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return False, f"{user_id}不存在"
        db.delete(user)
        db.commit()
        return True, f"{user_id}删除成功"
    finally:
        db.close()


# 聚合查询
def count_conversations_by_user():
    db = SessionLocal()
    try:
        from sqlalchemy import func
        res = (
            db.query(
                User.username,
                func.count(Conversation.id).label("msg_count")
            )
            .join(Conversation, User.id == Conversation.user_id)
            .group_by(User.id, User.username)
            .order_by(func.count(Conversation.id).desc())
            .all()
        )
        for r in res:
            print(f"{r.username}, {r.msg_count}条消息")
        return res
    finally:
        db.close()

count_conversations_by_user()
