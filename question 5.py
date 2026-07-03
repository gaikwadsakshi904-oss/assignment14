# Import NumPy
import numpy as np

# Create the given array
arr = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

# Print the array
print("Original Array:")
print(arr)

# Print first row
print("\nFirst Row:")
print(arr[0])

# Print last column
print("\nLast Column:")
print(arr[:, 3])

# Print center 2x2 submatrix
print("\nCenter 2x2 Submatrix:")
print(arr[1:3, 1:3])

# Print even numbers using boolean indexing
print("\nEven Numbers:")
print(arr[arr % 2 == 0])