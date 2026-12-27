# NumPy Program: Replace the Second Column in a 2D Array

## 🎯 Aim
To write a **NumPy** program that deletes the second column from a given 2D array and inserts a new column at the same position.

## 🧠 Algorithm
1. **Import NumPy**: Start by importing the NumPy library.
2. **Get Input**: Get a 2D NumPy array and a new column (as another array) from the user.
3. **Delete Column**: Use `np.delete()` to remove the second column (index 1) from the original array.
4. **Insert Column**: Use `np.insert()` to insert the new column at the second column's original position.
5. **Display Result**: Print the updated array with the replaced column.

## 🧾 Program
```python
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
```

## Output
![NumPy Replace Second Column Output](outputs/numpy_replace_column_output.png)

## Result
Thus, the NumPy program to delete and replace the second column of a 2D array was successfully executed and verified.
