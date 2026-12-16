import numpy as np

a = np.arange(1, 11)
print("1. Mang mot chieu:")
print(a)

b = np.random.randint(1, 11, (2, 3))
print("2. Mang 2x3:")
print(b)

c = np.eye(3)
print("3. Ma tran don vi:")
print(c)

d = np.random.randint(-1, 3, (3, 2, 5, 4))
print("4. Mang bon chieu:")
print(d)
