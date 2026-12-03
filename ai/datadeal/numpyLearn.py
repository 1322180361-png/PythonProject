from statistics import mean

import numpy as np
from numpy.matlib import empty

# 标量、元组、列表均可
a1 = np.array(1)  # 标量
print(a1)
a2 = np.array((1, 2, 3, 4))  # 元组
print(a2)
a3 = np.array([1, 2, 3, 4])  # 列表
print(a3)

# 指定数据类型
arr_f = np.array([1, 2, 3], dtype=np.float32)
print(arr_f)
arr_u = np.array([1.1, 2.9, 3, 4], dtype=np.uint8)  # 小数点会被抹去
print(arr_u)  # [1 2 3 4]

# 结构化数组
stu_type = np.dtype([("name", "U10"), ("age", "u1"), ("score", "f4")])
stu_arr = np.array([("张三", 10, 20), ("李四", 30, 40)], dtype=stu_type)
print(stu_arr["name"])

# # 生成特殊数组
# arr1 = np.arange(0,10,2)# 生成步长为2的数组，左闭右开
# print(arr1)
# arr2 = np.zeros((3,4)) # 全零数组
# print(arr2)
# arr3 = np.ones((2,3)) # 全1数组
# print(arr3)
# arr4 = np.full((3,4),5) # 填充5
# print(arr4)
# arr5 = np.linspace(0,10,5) # 0到10的5个等差点
# print(arr5)
# arr6 = np.logspace(0,3,4) # 10^0 到 10^3的4个对数等差点
# print(arr6)
# arr7 = np.empty((3,4))# 未初始化、随机垃圾值
# print(arr7)
# arr8 = np.eye(3) # 单位矩阵
# print(arr8)

# # 生成多维数组
# one_dim = np.array([2,4,1,6,0])
# print(one_dim)
# two_dim = np.array([[1,2,3],[4,5,6]])
# print(two_dim)
# three_dim = np.zeros((2,3,4))
# print(three_dim)
#
# # 数组属性
# arr = np.array([[1,2,3],[4,5,6]],dtype=np.int16)
# print(arr.shape) # 纬度大小
# print(arr.ndim) # 纬度数
# print(arr.size) # 元素总个数
# print(arr.dtype) # 数据类型
# print(arr.itemsize) # 每个元素的字节数
# print(arr.nbytes) # 总字节数

# 索引和切片
# 一维数组
# a = np.array([2,9,4,1])
# print(a[0],a[-1]) # 索引，正向索引，0表示第一个元素。负向索引，-1表示最后一个元素
# print(a[1:3]) # 左闭右开
# print(a[::-1]) # 逆序
# # 多维数组
# arr = np.array([[1,2,3],
#                 [4,5,6],
#                 [7,8,9]])
# print(arr[0,2]) # 第一行第三列
# print(arr[0:2,0]) # 前两行第一列
# print(arr[:,2]) # 所有行第三列
# # 花式索引 - 使用整数列表来获取任意位置的元素，不受连续或顺序牵制
# print(arr[[0,2]]) # 获取第一行和第三行
# # 布尔索引 - 使用布尔数组作为掩码来筛选满足特定条件的元素
# mask = arr > 3 # 生成布尔条件掩码
# print(arr[mask]) # 获取大于3的元素

# 数据类型转换
# arr = np.array([2.44,3.12,9.09])
# arr_int = arr.astype(np.int32)
# print(arr_int)

# # 形状转换
# arr = np.array(range(12)).reshape(3,4) # 将一维数组[0,11]变换成3行4列的二维数组
# print(arr)
# arr.resize(2,6) # 变为2行6列的数组，原地修改
# print(arr)
# # 展平
# a_flat = arr.flatten() # 返回副本，不影响原数组
# a_ravel = arr.ravel() # 返回视图，修改会影响原数组
#  # 转置，行变列，列变行
# print(arr.T)
# print(np.swapaxes(arr,0,1)) # 交换两个轴

# # 纬度增减
# arr = np.array([1,2,3])
# arr_exp = np.expand_dims(arr, axis=0) # 表示在轴0增减，形状变为一行三列
# print(arr_exp)
# arr_exp = np.expand_dims(arr_exp, axis=1) # 表示在轴1增加，形状变为三行一列
# print(arr_exp)
# arr_sq = arr_exp.squeeze() # 去除长度为1的纬度
# print(arr_sq)

#
# # 向量化运算
# # 标量与数组运算
# arr = np.array([1,2,3])
# print(arr + 5,arr * 2,arr / 2)
#
# # 数组间运算
# arr1 = np.array([1,2,3])
# arr2 = np.array([10,20,30])
# print(arr1 + arr2)
#
# arr1 = np.array([[1,2,3],[4,5,6]])
# arr2 = np.array([[10,20,30],[40,50,60]])
# print(arr1 + arr2)
#
# arr2 = np.array([10,20,30])
# print(arr2 + arr1)

# 生成随机数据
# np.random.seed(42)  # 固定种子（结果复现）
# print(np.random.rand(3, 2))  # 均匀分布[0,1)，形状(3,2)
# print(np.random.randn(1000).mean())  # 标准正态分布（均值0，标准差1），接近0
# print(np.random.normal(loc=1, scale=3, size=1000).std())  # 指定正态分布，接近3
# print(np.random.randint(10, 20, size=(2,3)))  # 随机整数
# # 打乱数组
# data = np.arange(10)
# np.random.shuffle(data)
# print(data)

# # 常用统计函数
# arr = np.array([[2,51,2],
#                  [9,1,4],
#                  [12,11,13]])
# print(np.mean(arr)) # 平均值
# print(np.max(arr)) # 最大值
# print(np.min(arr)) # 最小值
# print(np.median(arr)) # 中位数
# print(np.std(arr)) # 标准差
# print(np.var(arr)) # 方差
# # 指定轴统计
# print(arr.max(axis=0)) # 每列最大值
# print(arr.max(axis=1)) # 每行最大值
# # 条件筛选与where
# print(arr[arr > 6])
# idx = np.where(arr > 6) # 返回满足条件的索引元组
# print(idx)
# res = np.where(arr > 6, arr, 0) # 满足保留，否则置0
# print(res)
# res = np.where(arr > 6, '高','低') # 大于6，置高，否则置低
# print(res)
# # 排序
# sorted_arr = np.sort(arr, axis=0) # 沿列排序，返回副本
# print(sorted_arr)
# arr.sort(axis=1) # 原地排序
# print(arr)
# index = np.argsort(arr[:,0]) # 返回第一列排序索引
# print(index)

# 连接和分割
# a = np.array([[1,2,3],[4,5,6],[7,8,9]])
# b = np.array([[7,8,9]])
# # 垂直堆叠
# print(np.vstack((a,b)))
# # 水平堆叠
# print(np.hstack((a,b.T)))
# # 按列堆叠
# print(np.column_stack((a,b.T)))
# # 沿指定轴堆叠
# print(np.concatenate((a,b),axis=0))
# print(np.stack((a,a)))
# 分割
# arr = np.array([1,2,3,4,5,6])
# print(np.split(arr,2)) # 均匀分成两份
# print(np.split(arr,[2,4])) # 在索引2，4处分割
# print(np.hsplit(arr.reshape(2,3),[2])) # 水平分割
# print(np.array_split(arr,4)) # 不等分

# 矩阵运算
# 点积
arr1 = np.array([[1,2,3],[1,1,1]])
arr2 = np.array([[1,3],[4,5],[1,1]])
print(arr1 @ arr2)
# 内积（一维向量点积，多维按最后轴计算）
print(np.inner([1,2],[2,2])) # 6
# 外积（向量转置相乘）
print(np.outer([1,2,3],[6,8]))
# 逆矩阵
A = np.array([[1,2],[3,4]])
print(np.linalg.inv(A))
# 行列式
print(np.linalg.det(A))
# 特征值和特征向量
vals,vecs = np.linalg.eig(A)
print(vals,vecs)