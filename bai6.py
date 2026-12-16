import numpy as np

x = np.array([1, 2, 3])
print("1. Cong 5 vao tung phan tu:", x + 5)

Y = np.random.rand(3, 3)
print("2. Ma tran Y:")
print(Y)
print("Ma tran Y nhan voi 2:")
print(Y * 2)

Z = np.random.rand(3, 5)
print("3. Ma tran Z:")
print(Z)
print("Tich hai ma tran:")
print(np.dot(Y, Z))
