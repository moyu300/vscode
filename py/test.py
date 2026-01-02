import numpy as np

# 创建数组
array = np.array([1, 2, 3, 4, 5])
print("数组:", array)

# 创建全零数组
zeros = np.zeros((2, 3))
print("全零数组:\n", zeros)

# 创建全一数组
ones = np.ones((3, 2))
print("全一数组:\n", ones)

# 创建随机数组
random_array = np.random.rand(2, 2)
print("随机数组:\n", random_array)

# 数组形状
print("数组形状:", array.shape)

# 数组元素访问
print("第一个元素:", array[0])

# 数组切片
print("数组切片:", array[1:4])

# 数组运算
array2 = np.array([5, 4, 3, 2, 1])
print("数组相加:", array + array2)
print("数组相乘:", array * array2)

# 矩阵乘法
matrix1 = np.array([[1, 2], [3, 4]])
matrix2 = np.array([[5, 6], [7, 8]])
print("矩阵乘法:\n", np.dot(matrix1, matrix2))

# 求和与均值
print("数组求和:", np.sum(array))
print("数组均值:", np.mean(array))