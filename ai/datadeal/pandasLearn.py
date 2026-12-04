from operator import index

import pandas as pd
import numpy as np

#
# # 列表创建，自动生成0-based索引
# s1 = pd.Series([1,2,3,4,5,6])
# print(s1)
# # 字典创建，键作为索引
# s2 = pd.Series({'a':1,'b':2,'c':3})
# print(s2)
# # 指定索引和数据类型
# s3 = pd.Series([1,2,3,4],index = ['row1','row2','row3','row4'],dtype = 'int8')
# print(s3)
#
# # 核心属性
# s = pd.Series([5,6,np.nan,9],index=['a','b','c','d'],name='成绩')
# print(s)
# print(s.index)
# print(s.values)
# print(s.dtype)
# print(s.shape)
# print(s.hasnans) # 是否含有nan
# print(s.name)

# print(s.iloc[0]) # 按位置索引访问
# print(s.loc['d']) # 按标签位置访问
# print(s.at['a'])
# print(s[0:2]) # 按位置索引切片，左闭右开
# print(s['a':'c']) # 按标签索引切片，左右都闭

# 数据清洗
da = pd.Series([5, 6, 7, np.nan, 8, 5, 6, 7])
# clear = da.dropna() # 删除缺失值
# print(clear)
# fill = da.fillna(0) # 填充缺失值
# print(fill)
# dupl = s.drop_duplicates() # 删除重复值
# print(dupl)
# gre = da[da > 7] # 筛选大于7的值
# print(gre)
# isin = da.isin([5,6]) # 判断元素是否在指定列表中
# print(isin)

# # 数据转换
# print(da.apply(lambda x:x*2)) # 将函数逐元素应用
# print(da.map({6:66,7:77})) # 函数或字典映射
# print(da.replace({5:1}))
# # 排序
# da.sort_values() # 按值排序
# da.sort_index() # 按索引排序
#
# print(da.describe()) # 描述性统计
# print(da.rolling(window=3).sum()) # 滚动求和(固定窗口3)
# print(da.expanding().sum()) # 扩展求和，从起始到当前
# print(da.cumsum()) # 累计求和

# DataFrame
# 创建
df = pd.DataFrame({'姓名': ['张三', '李四', '王五'], '年龄': [12, 43, 21], '成绩': [99, 41, 80]})  # 字典创建
# print(df)
# 嵌套列表+columns参数创建
df2 = pd.DataFrame([['1001', 'aiden', 99], ['1002', 'alice', 88], ['1003', 'frank', 50]],
                   columns=['学号', '姓名', '分数'], index=['row1', 'row2', 'row3'])
# print(df2)
# print(df.shape) # 形状
# print(df.columns) # 列名索引
# print(df.index) # 行标签
# print(df.dtypes) # 每列数据类型
# print(df.info) # 数值列统计
# print(df.describe()) # 完整摘要

# 数据选择
# print(df['成绩']) # 单列
# print(df[['姓名','年龄']]) # 多列
# print(df[df["成绩"] > 70]) # 条件行
# print(df.loc[0,'成绩']) # 按标签定位
# print(df.iloc[0,2]) # 按位置定位
# print(df.loc[df['成绩'] > 80,'姓名'])

# 新增与删除列
# df['是否及格'] = df['成绩'] > 60 # 新增列
# print(df)
# df.drop(columns=['是否及格'], inplace=True)
# print(df)

# 缺失值处理
# df.isnull().sum() # 统计每列缺失值个数
# df.dropna() # 删除含缺失的行
# df.ffill() # 向前填充

# 分组聚合
# df = pd.DataFrame({'班级':['A','B','A','A','B'],'成绩':[85,78,98,73,58]})
# # 按班级计算平均分、最高分、人数
# res = df.groupby('班级').agg(
#     max = ('成绩','max'),
#     avg = ('成绩','mean'),
#     count = ('成绩','count')
# )
# print(res)

# 表格合并  pd.merge()类似数据库的join
df1 = pd.DataFrame({'ID': [1, 2, 3], '姓名': ['aiden', 'frank', 'oscar']})
df3 = pd.DataFrame({'ID': [2, 3, 4], '成绩': [88, 39, 90]})
# inner = pd.merge(df1,df3,on='ID',how='inner') # 内连接
# print(inner)
# left = pd.merge(df1,df3,on='ID',how='left') # 左连接
# print(left)
# outer = pd.merge(left,df3,on='ID',how='outer') # 外连接
# print(outer)

# pd.concat 按行或列拼接
# row = pd.concat([df1,df3],axis=0) # 按行拼接
# print(row)
# col = pd.concat([df1,df3],axis=1) # 按列拼接
# print(col)

# 数据导出和提取
# CSV
# df.to_csv('output.csv',index=False)
# pd.read_csv('iris.csv',encoding='utf-8')
# # Excel(多个sheet)
# with pd.ExcelWriter('output.xlsx') as writer:
#     df.to_excel(writer,sheet_name='Sheet1',index=False)
#     df3.to_excel(writer,sheet_name='Sheet2',index=False)
#
# # 读取Excel某个sheet
# pd.read_excel('output.xlsx',sheet_name='Sheet1')

import matplotlib.pyplot as plt
#
# 全局设置
plt.rcParams['font.sans-serif'] = [
    'SimHei',        # Windows
    'PingFang SC',   # Mac 苹方
    'Heiti TC',      # Mac 黑体
    'Noto Sans CJK SC' # Linux
]  # 显示中文
plt.rcParams['axes.unicode_minus'] = False  # 显示负号
# df4 = pd.DataFrame({'ID': [1, 2, 3, 4, 5, 6], '成绩': [88, 39, 90, 19, 59, 86]})
# df4['成绩'].plot(kind='line', title='成绩趋势', grid=True)
# plt.show()

# 总结和练习
# 1、读取和清洗
# data = pd.read_excel('source.xlsx').fillna(0)
# # 2、计算总分与几个判定
# data['总分'] = data['平时成绩'] * 0.3 + data['考试成绩'] * 0.7
# data['是否及格'] = data['总分'].apply(lambda x:'及格' if x >= 60 else '不及格')
# # 3、统计及格率
# pass_rate = (data['是否及格'] == '及格').mean()
# print(pass_rate)
# # 4、饼图
# counts = data['是否及格'].value_counts()
# counts.plot(kind = 'pie',autopct = '%1.1f%%',explode=(0,0.05))
# plt.title('及格率分布')
# plt.savefig('pass_rate.png')
# plt.show()

# Excel写入mysql
from sqlalchemy import create_engine
# 读取excel
data = pd.read_excel('source.xlsx')
engine = create_engine("mysql+pymysql://root:Root%40123456@127.0.0.1:3306/ai_chat_app?charset=utf8mb4", echo=False)
data.to_sql('student', con=engine, if_exists='replace', index=False)
print("写入数据成功")

# 从mysql中读取为DataFrame
# 方式1:使用read_sql_query进行条件读取
df = pd.read_sql_query("select * from student where '平时成绩' > 50", engine)
print(df)
# 方式2:使用read_sql_table 读取整表
df= pd.read_sql_table('student',engine)
print(df)