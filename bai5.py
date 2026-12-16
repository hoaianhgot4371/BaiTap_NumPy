import numpy as np

A = np.random.randint(-5, 11, (5, 7))
print("Mang A:")
print(A)

print("1. Tong cac phan tu:", np.sum(A))

print("2. Gia tri nho nhat tung cot:", np.min(A, axis=0))
print("   Gia tri lon nhat tung cot:", np.max(A, axis=0))

print("3. Do lech chuan theo hang:", np.std(A, axis=1))

print("4. Phuong sai theo cot:", np.var(A, axis=0))

print("5. Range theo cot:", np.ptp(A, axis=0))
