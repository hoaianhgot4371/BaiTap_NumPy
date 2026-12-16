import numpy as np

x = np.array([[1, 2], [3, 4]])

print("1. Mang 4x1:")
print(x.reshape(4, 1))

y = np.array([[5, 6]])
print("2. Noi theo chieu ngang:")
print(np.concatenate((x, y.T), axis=1))

y = np.array([[5, 6]])
print("3. Noi theo chieu doc:")
print(np.concatenate((x, y), axis=0))
