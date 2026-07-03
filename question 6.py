# Import NumPy
import numpy as np

# Create a 5x5 matrix with random integers from 1 to 100
arr = np.random.randint(1, 101, size=(5, 5))

# Print the original matrix
print("Original Matrix:")
print(arr)

# Print diagonal elements
print("\nDiagonal Elements:")
print(arr.diagonal())

# Print elements greater than 50
print("\nElements Greater Than 50:")
print(arr[arr > 50])

# Replace elements less than 30 with 0
arr[arr < 30] = 0

# Print modified matrix
print("\nModified Matrix:")
print(arr)