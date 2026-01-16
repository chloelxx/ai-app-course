import numpy as np
import matplotlib.pyplot as plt

dt = np.dtype(np.int32)
print(dt)

student = np.dtype([('name','S20'), ('age', 'i1'), ('marks', 'f4')]) 
a = np.array([('abc', 21, 50),('xyz', 18, 75)], dtype = student) 
print(a)

b= np.array([[1,2,3],[4,5,6]]) 
b.shape =  (1,6)  
print(np.empty([3,2], dtype = float, order = 'C'))
print (b,b.shape)

# 使用 range 函数创建列表对象  
list=range(5)
it=iter(list)
 
print("list,it:",list)
# 使用迭代器创建 ndarray 
x=np.fromiter(it, dtype=float)
print(x)

# 生成模拟数据
aa=np.random.rand(100, 1)
X = 2 * aa
print("x:", X,aa)
y = 4 + 3 * X + np.random.randn(100, 1)

# 计算最优参数
X_b = np.c_[np.ones((100, 1)), X]  # 添加偏置项
theta_best = np.linalg.inv(X_b.T.dot(X_b)).dot(X_b.T).dot(y)

# 梯度下降实现
alpha = 0.1  # 学习率
n_iterations = 1000
m = 100

# 随机初始化参数
theta = np.random.randn(2, 1)

for iteration in range(n_iterations):
    gradients = 2/m * X_b.T.dot(X_b.dot(theta) - y)
    theta = theta - alpha * gradients

print("最优参数（解析解）:", theta_best.T)
print("最优参数（梯度下降）:", theta.T)