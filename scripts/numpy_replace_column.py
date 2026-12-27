import numpy as np

rows = int(input("Enter number of rows: "))
data = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i + 1} elements (space-separated): ").split()))
    data.append(row)

arr = np.array(data)
new_col = list(map(int, input("Enter new second column elements (space-separated): ").split()))

arr_deleted = np.delete(arr, 1, axis=1)
updated_arr = np.insert(arr_deleted, 1, new_col, axis=1)

print("Original array:")
print(arr)
print("Updated array:")
print(updated_arr)
