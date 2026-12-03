from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

# 1、创建engine，连接数据库
engine = create_engine("mysql+pymysql://root:Root%40123456@127.0.0.1:3306/ai_chat_app?charset=utf8mb4", echo=False)
# 2、创建会话工厂
SessionLocal = sessionmaker(bind=engine)
# 3、创建模型基类
Base = declarative_base()