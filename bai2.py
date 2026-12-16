import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print("1. Phan tu hang 2, cot 3:", arr[1, 2])

print("2. Hai hang dau tien:")
print(arr[:2])

print("3. Cot cuoi cung:")
print(arr[:, -1])

print("4. Ma tran vuong:")
print(arr[::2, ::2])
