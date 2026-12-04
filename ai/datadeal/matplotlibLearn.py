import matplotlib.pyplot as plt
import numpy as np

# 全局设置
plt.rcParams['font.sans-serif'] = [
    'SimHei',  # Windows
    'PingFang SC',  # Mac 苹方
    'Heiti TC',  # Mac 黑体
    'Noto Sans CJK SC'  # Linux
]  # 显示中文
plt.rcParams['axes.unicode_minus'] = False  # 显示负号

# 准备数据
x = np.linspace(0, 2 * np.pi, 50)
y = np.sin(x)
# 绘图
plt.plot(x, y,'r-o',label='sin(x)')
plt.title('正弦曲线')
plt.xlabel('x')
plt.ylabel('y')
plt.legend() # 显示label标签
plt.grid(True)
plt.show()
