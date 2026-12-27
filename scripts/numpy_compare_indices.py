import numpy as np

x = np.array([1, 8, 3, 5, 10])
y = np.array([2, 8, 1, 7, 10])

print("Array x:", x)
print("Array y:", y)
print("x > y:", x > y)
print("x == y:", x == y)
indices = np.where(x >= y)[0]
print("Indices where x >= y:", indices)
